import { useCallback, useEffect, useState, type FormEvent } from "react";
import { ABGEMELDET, Dienstfehler, holeIch, meldeAn } from "./api";
import { App } from "./App";
import type { Ich } from "./typen";
import { ZugangKontext } from "./zugang";

// Fragt den Dienst, wer vor der Oberfläche sitzt. Im Firmenbetrieb steht vor allem
// anderen die Anmeldung mit dem Domänenkonto.
export function Zugangstor() {
  const [ich, setzeIch] = useState<Ich | null>(null);
  const [dienstWeg, setzeDienstWeg] = useState(false);

  const lade = useCallback(async () => {
    try {
      setzeIch(await holeIch());
      setzeDienstWeg(false);
    } catch {
      setzeDienstWeg(true);
    }
  }, []);

  useEffect(() => {
    void lade();
    const hoere = () => void lade();
    window.addEventListener(ABGEMELDET, hoere);
    return () => window.removeEventListener(ABGEMELDET, hoere);
  }, [lade]);

  if (ich === null) {
    return dienstWeg ? (
      <div className="anmeldung">
        <p role="alert">
          <strong>Der Dienst antwortet nicht.</strong>
        </p>
        <button type="button" onClick={() => void lade()}>
          Erneut versuchen
        </button>
      </div>
    ) : null;
  }
  if (ich.firmenbetrieb && !ich.angemeldet) {
    return <Anmeldung nachAnmeldung={lade} />;
  }
  return (
    <ZugangKontext.Provider value={ich}>
      <App />
    </ZugangKontext.Provider>
  );
}

function Anmeldung({ nachAnmeldung }: { nachAnmeldung: () => Promise<void> }) {
  const [name, setzeName] = useState("");
  const [kennwort, setzeKennwort] = useState("");
  const [meldung, setzeMeldung] = useState<string | null>(null);
  const [laeuft, setzeLaeuft] = useState(false);

  async function sende(ereignis: FormEvent) {
    ereignis.preventDefault();
    setzeLaeuft(true);
    setzeMeldung(null);
    try {
      await meldeAn(name, kennwort);
      setzeKennwort("");
      await nachAnmeldung();
    } catch (f) {
      setzeMeldung(f instanceof Dienstfehler ? f.message : "Die Anmeldung ist fehlgeschlagen.");
    } finally {
      setzeLaeuft(false);
    }
  }

  return (
    <form className="anmeldung" onSubmit={sende} aria-label="Anmeldung">
      <div className="marke" aria-hidden="true">
        docnode
      </div>
      <h1>Anmelden</h1>
      <p>Mit Ihrem Benutzernamen und Kennwort aus dem Firmennetz.</p>
      <label>
        Benutzername
        <input
          type="text"
          value={name}
          autoComplete="username"
          autoCapitalize="none"
          spellCheck={false}
          autoFocus
          required
          onChange={(e) => setzeName(e.target.value)}
        />
      </label>
      <label>
        Kennwort
        <input
          type="password"
          value={kennwort}
          autoComplete="current-password"
          required
          onChange={(e) => setzeKennwort(e.target.value)}
        />
      </label>
      {meldung && (
        <p className="anmeldung-fehler" role="alert">
          {meldung}
        </p>
      )}
      <button type="submit" className="haupt gross" disabled={laeuft}>
        {laeuft ? "Prüft …" : "Anmelden"}
      </button>
      <p className="zusage">Sie finden nur Dokumente, die Sie auch im Laufwerk öffnen dürfen.</p>
    </form>
  );
}
