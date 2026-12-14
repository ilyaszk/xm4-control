using System.Globalization;

namespace Xm4Control.Core;

/// <summary>
/// Langue des textes visibles : français, anglais ou portugais (Brésil).
/// Sous Windows, suit la langue d'affichage (fr / pt / sinon en) ; l'appli peut imposer l'une d'elles.
/// Chaque texte s'écrit côte à côte : <c>T("Bruit", "Noise", "Ruído")</c>.
/// </summary>
public static class Lang
{
    public static string Code { get; private set; } = DetectSystem();

    public static bool IsFrench => Code == "fr";

    public static bool IsPortuguese => Code == "pt";

    public static bool SystemIsFrench => CultureInfo.CurrentUICulture.TwoLetterISOLanguageName == "fr";

    public static bool SystemIsPortuguese => CultureInfo.CurrentUICulture.TwoLetterISOLanguageName == "pt";

    /// <summary>Impose "fr", "en" ou "pt" ; null (ou tout autre code) suit la langue de Windows.</summary>
    public static void Set(string? code) => Code = code switch
    {
        "fr" => "fr",
        "en" => "en",
        "pt" => "pt",
        _ => DetectSystem(),
    };

    private static string DetectSystem()
    {
        var two = CultureInfo.CurrentUICulture.TwoLetterISOLanguageName;
        return two switch
        {
            "fr" => "fr",
            "pt" => "pt",
            _ => "en",
        };
    }

    /// <summary>Texte visible dans la langue en cours (français, anglais, portugais brésilien).</summary>
    public static string T(string french, string english, string portuguese) => Code switch
    {
        "fr" => french,
        "pt" => portuguese,
        _ => english,
    };

    /// <summary>Compatibilité bi-langue : en portugais, reprend l'anglais si la 3ᵉ forme n'est pas fournie.</summary>
    public static string T(string french, string english) => T(french, english, english);

    /// <summary>Pourcentage : espace avant le signe en français et en portugais.</summary>
    public static string Percent(int value) => Code is "fr" or "pt" ? $"{value} %" : $"{value}%";
}
