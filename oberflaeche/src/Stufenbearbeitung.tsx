import { useEffect, useRef, useState } from "react";
import { speichereKlassifizierung } from "./api";
import { stufenName, verschiebe } from "./hilfen";
import type { Klassifizierung, Regel } from "./typen";

interface Zeile {
  schluessel: string; // nur für React, bleibt beim Umbenennen und Verschieben gleich
  kennung?: string; // fehlt bei einer neuen Stufe
  name: string;
}

const REGELARTEN: Record<Regel["art"], string> = {
  pfad: "Pfad enthält",
  text: "Text enthält",
  personendaten: "Personenbezogene Daten",
};

function zeilenAus(k: Klassifizierung): Zeile[] {
  return k.stufen.map((s) => ({ schluessel: s.kennung, kennung: s.kennung, name: s.name }));
}

/** Stufen umbenennen, anfügen, umordnen, entfernen und die Standardstufe wählen.
 *  Die Regeln werden nur gezeigt und beim Speichern unverändert mitgeschickt. */
export function Stufenbearbeitung(props: { klassifizierung: Klassifizierung; gespeichert: () => void }) {
  const { klassifizierung, gespeichert } = props;
  const [zeilen, setzeZeilen] = useState<Zeile[]>(() => zeilenAus(klassifizierung));
  const [standard, setzeStandard] = useState(klassifizierung.standard);
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [meldung, setzeMeldung] = useState<string | null>(null);
  const [speichert, setzeSpeichert] = useState(false);
  const laufend = useRef(0);

  const vorlage = JSON.stringify([klassifizierung.stufen, klassifizierung.standard]);
  const entwurf = JSON.stringify([
    zeilen.map((z) => ({ kennung: z.kennung, name: z.name.trim() })),
    standard,
  ]);
  const geaendert = vorlage !== entwurf;

  // Neuer Stand vom Dienst: Entwurf verwerfen.
  useEffect(() => {
    setzeZeilen(zeilenAus(klassifizierung));
    setzeStandard(klassifizierung.standard);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vorlage]);

  function aendere(neu: Zeile[]) {
    setzeZeilen(neu);
    setzeMeldung(null);
  }

  function fuegeAn() {
    laufend.current += 1;
    aendere([...zeilen, { schluessel: `neu-${laufend.current}`, name: "" }]);
  }

  async function speichere() {
    setzeSpeichert(true);
    setzeMeldung(null);
    try {
      await speichereKlassifizierung({
        stufen: zeilen.map((z) =>
          z.kennung ? { kennung: z.kennung, name: z.name.trim() } : { name: z.name.trim() },
        ),
        standard,
        regeln: klassifizierung.regeln,
      });
      setzeFehler(null);
      setzeMeldung("Gespeichert. Die Vorschläge werden neu berechnet.");
      gespeichert();
    } catch (f) {
      setzeFehler((f as Error).message);
    } finally {
      setzeSpeichert(false);
    }
  }

  function verwirf() {
    setzeZeilen(zeilenAus(klassifizierung));
    setzeStandard(klassifizierung.standard);
    setzeFehler(null);
  }

  const leererName = zeilen.some((z) => !z.name.trim());
  // Die Regeln gehen unverändert mit. Eine Stufe, auf die eine Regel zeigt, lehnt der Dienst deshalb ab.
  const inRegeln = new Set(klassifizierung.regeln.map((r) => r.stufe));

  function sperre(z: Zeile): string | undefined {
    if (!z.kennung) return undefined;
    if (z.kennung === standard) return "Die Standardstufe bleibt";
    if (inRegeln.has(z.kennung)) return "Eine Regel verweist auf diese Stufe";
    return undefined;
  }

  return (
    <div className="stufen">
      <p className="angabe">
        Reihenfolge von oben nach unten: steigender Schutzbedarf. Eine Stufe lässt sich nicht
        entfernen, solange sie vergeben ist oder eine Regel auf sie verweist.
      </p>
      <ol className="stufenliste">
        {zeilen.map((z, i) => {
          const nennung = z.name.trim() || `Stufe ${i + 1}`;
          return (
            <li key={z.schluessel}>
              <input
                type="text"
                aria-label={`Name der Stufe ${i + 1}`}
                value={z.name}
                placeholder="Name der neuen Stufe"
                onChange={(e) =>
                  aendere(zeilen.map((x) => (x === z ? { ...x, name: e.target.value } : x)))
                }
              />
              <label className="standardwahl" title={z.kennung ? undefined : "Erst nach dem Speichern wählbar"}>
                <input
                  type="radio"
                  name="standardstufe"
                  checked={!!z.kennung && z.kennung === standard}
                  disabled={!z.kennung}
                  onChange={() => {
                    if (z.kennung) setzeStandard(z.kennung);
                    setzeMeldung(null);
                  }}
                />
                Standard
              </label>
              <button
                type="button"
                aria-label={`${nennung} nach oben`}
                disabled={i === 0}
                onClick={() => aendere(verschiebe(zeilen, i, -1))}
              >
                ↑
              </button>
              <button
                type="button"
                aria-label={`${nennung} nach unten`}
                disabled={i === zeilen.length - 1}
                onClick={() => aendere(verschiebe(zeilen, i, 1))}
              >
                ↓
              </button>
              <button
                type="button"
                className="gefahr"
                aria-label={`${nennung} entfernen`}
                disabled={zeilen.length <= 1 || !!sperre(z)}
                title={sperre(z)}
                onClick={() => aendere(zeilen.filter((x) => x !== z))}
              >
                Entfernen
              </button>
              {!z.kennung && <span className="kennzeichen sanft">neu</span>}
            </li>
          );
        })}
      </ol>
      <div className="ordner-knoepfe">
        <button type="button" onClick={fuegeAn}>
          Stufe anfügen
        </button>
        <button
          type="button"
          className="haupt"
          disabled={!geaendert || leererName || speichert}
          onClick={() => void speichere()}
        >
          Stufen speichern
        </button>
        {geaendert && (
          <button type="button" className="still" onClick={verwirf}>
            Änderungen verwerfen
          </button>
        )}
      </div>
      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}
      {meldung && !geaendert && (
        <p className="angabe" role="status">
          {meldung}
        </p>
      )}

      <details className="aufklapper">
        <summary>Regeln für die Vorschläge ({klassifizierung.regeln.length})</summary>
        <p className="angabe">
          Die Regeln erzeugen nur Vorschläge. Sie werden hier nicht bearbeitet, sondern über{" "}
          <code>docnode klassifizierung --laden DATEI</code> geändert. Trifft keine Regel zu, wird die
          Standardstufe „{stufenName(klassifizierung.stufen, klassifizierung.standard)}“ vorgeschlagen.
        </p>
        <ol className="regelliste">
          {klassifizierung.regeln.map((r, i) => (
            <li key={i}>
              <strong>{REGELARTEN[r.art] ?? r.art}</strong>
              {r.ab > 1 && ` (mindestens ${r.ab}-mal)`}: <span className="woerter">{r.woerter.join(", ")}</span>{" "}
              → <span className="vorschlag">{stufenName(klassifizierung.stufen, r.stufe)}</span>
            </li>
          ))}
        </ol>
      </details>
    </div>
  );
}
