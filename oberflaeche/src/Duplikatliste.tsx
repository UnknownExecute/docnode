import { useEffect, useState } from "react";
import { holeDuplikate } from "./api";
import { formatiereDatum, formatiereGroesse, mehrzahl, prozent, stufenName } from "./hilfen";
import type { Duplikatgruppe, Stufe } from "./typen";

const ARTEN: Record<Duplikatgruppe["art"], string> = {
  gleich: "gleiche Datei",
  inhaltsgleich: "gleicher Text",
  aehnlich: "ähnlicher Text",
};

export function Duplikatliste(props: { ordner: string; stand: number; stufen: Stufe[] }) {
  const { ordner, stand, stufen } = props;
  const [gruppen, setzeGruppen] = useState<Duplikatgruppe[] | null>(null);
  const [fehler, setzeFehler] = useState<string | null>(null);

  useEffect(() => {
    const abbruch = new AbortController();
    holeDuplikate(ordner, abbruch.signal)
      .then((daten) => {
        setzeGruppen(daten);
        setzeFehler(null);
      })
      .catch((f: Error) => {
        if (!abbruch.signal.aborted) setzeFehler(f.message);
      });
    return () => abbruch.abort();
  }, [ordner, stand]);

  if (fehler) {
    return (
      <p className="meldung fehler" role="alert">
        {fehler}
      </p>
    );
  }
  if (!gruppen) return <p className="leer-hinweis">Lädt …</p>;
  if (gruppen.length === 0) return <p className="leer-hinweis">Keine Duplikate gefunden.</p>;

  return (
    <ul className="gruppenliste">
      {gruppen.map((g) => (
        <li key={g.nummer} className="karte" id={`duplikat-${g.nummer}`}>
          <p className="karten-kopf">
            <strong>Gruppe {g.nummer}</strong>
            <span className="kennzeichen">{ARTEN[g.art] ?? g.art}</span>
            <span className="angabe">
              {prozent(g.aehnlichkeit)} Übereinstimmung · {mehrzahl(g.dateien.length, "Datei", "Dateien")}
              {g.ueberzaehlig > 0 && ` · ${formatiereGroesse(g.ueberzaehlig)} mehrfach belegt`}
            </span>
          </p>
          <ul className="dateiliste">
            {g.dateien.map((d) => (
              <li key={d.pfad}>
                <span className="dateipfad">{d.pfad}</span>
                <span className="angabe">
                  {formatiereGroesse(d.groesse)} · geändert {formatiereDatum(d.geaendert)} ·{" "}
                  {d.stufe
                    ? `bestätigt: ${stufenName(stufen, d.stufe)}`
                    : `Vorschlag: ${stufenName(stufen, d.vorschlag)}`}
                </span>
              </li>
            ))}
          </ul>
        </li>
      ))}
    </ul>
  );
}
