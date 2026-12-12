import { useEffect, useState, type FormEvent } from "react";
import { fuegeOrdnerHinzu, holeVerzeichnisse } from "./api";
import type { Verzeichnisse } from "./typen";

/** Ordnerwahl: Der Browser kennt keine echten Pfade, deshalb wird über den Dienst geblättert. */
export function Ordnerwahl(props: { fertig: () => void; abbrechen: () => void }) {
  const [ansicht, setzeAnsicht] = useState<Verzeichnisse | null>(null);
  const [eingabe, setzeEingabe] = useState("");
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [laeuft, setzeLaeuft] = useState(false);

  async function gehe(pfad: string | null) {
    try {
      const daten = await holeVerzeichnisse(pfad);
      setzeAnsicht(daten);
      setzeEingabe(daten.pfad ?? "");
      setzeFehler(null);
    } catch (f) {
      setzeFehler((f as Error).message);
    }
  }

  useEffect(() => {
    void gehe(null);
  }, []);

  async function hinzufuegen(ereignis: FormEvent) {
    ereignis.preventDefault();
    const pfad = eingabe.trim();
    if (!pfad || laeuft) return;
    setzeLaeuft(true);
    try {
      await fuegeOrdnerHinzu(pfad);
      props.fertig();
    } catch (f) {
      setzeFehler((f as Error).message);
    } finally {
      setzeLaeuft(false);
    }
  }

  const inStart = !ansicht || ansicht.pfad === null;

  return (
    <form className="ordnerwahl" onSubmit={hinzufuegen} aria-label="Ordner hinzufügen">
      <label htmlFor="ordnerwahl-pfad">Ordner</label>
      <div className="ordnerwahl-eingabe">
        <input
          id="ordnerwahl-pfad"
          type="text"
          value={eingabe}
          placeholder="Pfad eintippen oder unten auswählen"
          spellCheck={false}
          autoComplete="off"
          onChange={(e) => setzeEingabe(e.target.value)}
        />
        <button
          type="button"
          onClick={() => void gehe(eingabe.trim() || null)}
          title="Diesen Pfad unten anzeigen"
        >
          Anzeigen
        </button>
      </div>

      <div className="ordnerwahl-liste" role="group" aria-label="Unterordner">
        {!inStart && (
          <button
            type="button"
            className="ordnerwahl-zeile eltern"
            onClick={() => void gehe(ansicht!.eltern)}
          >
            ↑ Übergeordneter Ordner
          </button>
        )}
        {ansicht?.eintraege.map((e) => (
          <button
            type="button"
            key={e.pfad}
            className="ordnerwahl-zeile"
            onClick={() => void gehe(e.pfad)}
          >
            <span aria-hidden="true" className="ordnersymbol" />
            {e.name}
          </button>
        ))}
        {ansicht && ansicht.eintraege.length === 0 && (
          <p className="leer-hinweis">Keine Unterordner.</p>
        )}
        {!ansicht && !fehler && <p className="leer-hinweis">Lädt …</p>}
      </div>

      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}

      <div className="ordnerwahl-knoepfe">
        <button type="submit" className="haupt" disabled={!eingabe.trim() || laeuft}>
          Diesen Ordner hinzufügen
        </button>
        <button type="button" onClick={props.abbrechen}>
          Abbrechen
        </button>
      </div>
    </form>
  );
}
