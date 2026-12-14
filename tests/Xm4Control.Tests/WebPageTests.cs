using System.Text.RegularExpressions;

namespace Xm4Control.Tests;

/// <summary>
/// La page de la fenêtre principale est écrite en français ; en anglais / portugais, app.js remplace le texte
/// d'un élément par data-en / data-pt, et les attributs par data-en-* / data-pt-*. Rien de traduit ne doit
/// manquer de version anglaise ni portugaise.
/// </summary>
public class WebPageTests
{
    // Identiques dans toutes les langues.
    private static readonly HashSet<string> SameInAllLanguages =
        ["XM4", "Control", "XM4 Control", "Speak-to-Chat", "DSEE Extreme", "Codec", "Firmware", "Ctrl", "Alt", "N", "Navigation"];

    // Commentaires, scripts et titre à part ; puis balises et textes.
    private static readonly Regex Tokens = new(@"<!--.*?-->|<(script|style|title)\b.*?</\1>|<[^>]+>|[^<]+", RegexOptions.Singleline);
    private static readonly Regex Attribute = new(@"([\w-]+)=""([^""]*)""");

    [Fact]
    public void EveryText_HasEnglishVersion()
    {
        var tokens = ReadTokens();
        var missing = new List<string>();
        for (var i = 1; i < tokens.Count - 1; i++)
        {
            var text = tokens[i].Trim();
            if (tokens[i].StartsWith('<') || !text.Any(char.IsLetter) || SameInAllLanguages.Contains(text)) continue;
            // Traduit : l'élément ne contient que ce texte et porte data-en.
            if (!(tokens[i - 1].Contains(" data-en=") && tokens[i + 1].StartsWith("</"))) missing.Add(text);
        }
        Assert.Empty(missing);
    }

    [Fact]
    public void EveryText_HasPortugueseVersion()
    {
        var tokens = ReadTokens();
        var missing = new List<string>();
        for (var i = 1; i < tokens.Count - 1; i++)
        {
            var text = tokens[i].Trim();
            if (tokens[i].StartsWith('<') || !text.Any(char.IsLetter) || SameInAllLanguages.Contains(text)) continue;
            if (!(tokens[i - 1].Contains(" data-pt=") && tokens[i + 1].StartsWith("</"))) missing.Add(text);
        }
        Assert.Empty(missing);
    }

    [Fact]
    public void TranslatedElements_ContainOnlyText()
    {
        // data-en / data-pt remplacent tout le contenu de l'élément : un élément enfant serait perdu.
        var tokens = ReadTokens();
        var broken = tokens
            .Select((token, i) => (token, i))
            .Where(t => (t.token.Contains(" data-en=") || t.token.Contains(" data-pt="))
                && !(t.i + 2 < tokens.Count && !tokens[t.i + 1].StartsWith('<') && tokens[t.i + 2].StartsWith("</")))
            .Select(t => t.token);
        Assert.Empty(broken);
    }

    [Fact]
    public void EveryAccessibleName_HasEnglishAndPortugueseVersions()
    {
        var missing = new List<string>();
        foreach (var tag in ReadTokens().Where(t => t.StartsWith('<') && !t.StartsWith("<!--")))
        {
            var attributes = Attribute.Matches(tag).ToDictionary(a => a.Groups[1].Value, a => a.Groups[2].Value);
            foreach (var name in new[] { "aria-label", "alt" })
            {
                if (!attributes.TryGetValue(name, out var value) || SameInAllLanguages.Contains(value)) continue;
                if (!attributes.ContainsKey("data-en-" + name)) missing.Add("en:" + value);
                if (!attributes.ContainsKey("data-pt-" + name)) missing.Add("pt:" + value);
            }
        }
        Assert.Empty(missing);
    }

    [Fact]
    public void ScriptTexts_HaveAllThreeLanguages()
    {
        // T(fr, en, pt) dans app.js : un argument oublié afficherait « undefined » dans l'appli.
        var script = File.ReadAllText(WebPath("app.js"));
        var incomplete = new List<string>();
        foreach (Match call in Regex.Matches(script, @"(?<![\w.$])T\("))
        {
            var (count, end) = CountArguments(script, call.Index + call.Length);
            if (count != 3) incomplete.Add(script[call.Index..end]);
        }
        Assert.NotEmpty(Regex.Matches(script, @"(?<![\w.$])T\("));
        Assert.Empty(incomplete);
    }

    // Arguments de premier niveau d'un appel, en sautant les chaînes ('…', "…", `…`) et les parenthèses imbriquées.
    private static (int Count, int End) CountArguments(string code, int start)
    {
        var count = 1;
        var depth = 0;
        for (var i = start; i < code.Length; i++)
        {
            var c = code[i];
            if (c is '\'' or '"' or '`')
            {
                for (i++; code[i] != c; i++)
                    if (code[i] == '\\') i++;
            }
            else if (c is '(' or '[' or '{') depth++;
            else if (c is ')' or ']' or '}')
            {
                if (depth-- == 0) return (count, i + 1);
            }
            else if (c == ',' && depth == 0) count++;
        }
        throw new InvalidOperationException("Appel T( non fermé dans app.js.");
    }

    private static List<string> ReadTokens() =>
        [.. Tokens.Matches(File.ReadAllText(WebPath("index.html"))).Select(m => m.Value).Where(t => t.Trim().Length > 0)];

    private static string WebPath(string file)
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (!File.Exists(Path.Combine(dir.FullName, "Xm4Control.slnx"))) dir = dir.Parent!;
        return Path.Combine(dir.FullName, "src", "Xm4Control.App", "Web", file);
    }
}
