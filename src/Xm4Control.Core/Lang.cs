using System.Globalization;

namespace Xm4Control.Core;

/// <summary>
/// Langue des textes visibles : français, anglais ou portugais du Brésil. Suit la langue d'affichage de Windows
/// (anglais si ce n'est aucune des trois) ; l'appli peut en imposer une. Chaque texte s'écrit dans les trois
/// langues, côte à côte : <c>T("Bruit", "Noise", "Ruído")</c>. Pas de version à deux arguments : une
/// traduction oubliée bloque la compilation au lieu de s'afficher en anglais.
/// </summary>
public static class Lang
{
    /// <summary>Langue en cours : "fr", "en" ou "pt".</summary>
    public static string Code { get; private set; } = SystemCode;

    private static string SystemCode => CultureInfo.CurrentUICulture.TwoLetterISOLanguageName switch
    {
        "fr" => "fr",
        "pt" => "pt",
        _ => "en",
    };

    /// <summary>Impose "fr", "en" ou "pt" ; null (ou tout autre code) suit la langue de Windows.</summary>
    public static void Set(string? code) => Code = code is "fr" or "en" or "pt" ? code : SystemCode;

    /// <summary>Texte visible dans la langue en cours.</summary>
    public static string T(string french, string english, string portuguese) => Code switch
    {
        "fr" => french,
        "pt" => portuguese,
        _ => english,
    };

    /// <summary>Pourcentage, avec une espace avant le signe en français seulement (« 80% » au Brésil).</summary>
    public static string Percent(int value) => Code == "fr" ? $"{value} %" : $"{value}%";
}
