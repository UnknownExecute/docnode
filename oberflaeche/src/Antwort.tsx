import { useEffect, useRef, useState, type ReactNode } from "react";
import { frageAssistent } from "./api";
import { ordnerAnzeige, seitenangabe } from "./hilfen";
import type { Antwortquelle, Assistentantwort, Assistentstand } from "./typen";

// Zerlegt den Antworttext an den Belegen [1], [2] ...
function mitBelegen(text: string, quellen: Antwortquelle[], waehle: (q: Antwortquelle) => void): ReactNode[] {
  const teile: ReactNode[] = [];
  const muster = /\[(\d+)\]/g;
  let ende = 0;
  for (let fund = muster.exec(text); fund; fund = muster.exec(text)) {
    const quelle = quellen.find((q) => q.nummer === Number(fund![1]));
    if (!quelle) continue;
    teile.push(text.slice(ende, fund.index));
    teile.push(
      <button
        key={fund.index}
        type="button"
        className="beleg"
        title={`${quelle.name}${quelle.seitenwort ? `, ${quelle.seitenwort} ${quelle.seite}` : ""}`}
        aria-label={`Quelle ${quelle.nummer} zeigen`}
        onClick={() => waehle(quelle)}
      >
        {quelle.nummer}
      </button>,
    );
    ende = fund.index + fund[0].length;
  }
  teile.push(text.slice(ende));
  return teile;
}

/** Antwort des Assistenten zur aktuellen Frage. Gefragt wird erst auf Knopfdruck:
 * Ein lokales Modell braucht ohne Grafikkarte lange, und bei Claude verlässt die Frage das Haus. */
export function Antwort(props: {
  frage: string;
  assistent: Assistentstand;
  waehle: (quelle: Antwortquelle) => void;
}) {
  const { frage, assistent } = props;
  const [antwort, setzeAntwort] = useState<Assistentantwort | null>(null);
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [laeuft, setzeLaeuft] = useState(false);
  const abbruch = useRef<AbortController | null>(null);

  useEffect(() => {
    setzeAntwort(null);
    setzeFehler(null);
    setzeLaeuft(false);
    return () => abbruch.current?.abort();
  }, [frage]);

  function frageJetzt() {
    abbruch.current?.abort();
    const steuerung = new AbortController();
    abbruch.current = steuerung;
    setzeLaeuft(true);
    setzeFehler(null);
    frageAssistent(frage, steuerung.signal)
      .then((daten) => {
        setzeAntwort(daten);
        setzeLaeuft(false);
      })
      .catch((f: Error) => {
        if (steuerung.signal.aborted) return;
        setzeFehler(f.message);
        setzeLaeuft(false);
      });
  }

  const cloud = assistent.ort === "claude";
  const woher = (ort: string, modell: string | null) =>
    ort === "claude" ? `Claude (Anthropic, Cloud${modell ? `, ${modell}` : ""})` : `lokalem Sprachmodell${modell && modell !== "lokales Modell" ? ` (${modell})` : ""}`;

  return (
    <section className="antwort" aria-label="Antwort des Assistenten">
      {!antwort && (
        <div className="antwort-start">
          <button type="button" className="haupt" disabled={laeuft} onClick={frageJetzt}>
            {laeuft ? "Antwort wird geschrieben …" : "Antwort aus den Dokumenten"}
          </button>
          <span className="antwort-zusage">
            {laeuft
              ? cloud
                ? "Claude liest die Fundstellen."
                : "Das lokale Modell liest die Fundstellen. Ohne Grafikkarte dauert das etwa eine Minute."
              : cloud
                ? `Frage und Fundstellen gehen an Anthropic${
                    assistent.cloud_stufen.length ? ` (nur Stufen: ${assistent.cloud_stufen.join(", ")})` : ""
                  }.`
                : "Läuft auf diesem Rechner, nichts verlässt das Haus."}
          </span>
        </div>
      )}
      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}
      {antwort && (
        <>
          <p className={antwort.gefunden && !antwort.belegt ? "antwort-text unbelegt" : "antwort-text"}>
            {mitBelegen(antwort.antwort, antwort.quellen, props.waehle)}
          </p>
          {antwort.quellen.length > 0 && (
            <ol className="antwort-quellen" aria-label="Quellen">
              {antwort.quellen.map((quelle) => (
                <li key={quelle.nummer}>
                  <button type="button" onClick={() => props.waehle(quelle)} title={quelle.auszug}>
                    <span className="beleg" aria-hidden="true">
                      {quelle.nummer}
                    </span>
                    <span className="quelle-name">{quelle.name}</span>
                    {seitenangabe(quelle.seitenwort, quelle.seite) && (
                      <span className="quelle-seite">{seitenangabe(quelle.seitenwort, quelle.seite)}</span>
                    )}
                    <span className="quelle-pfad">{ordnerAnzeige(quelle.pfad)}</span>
                  </button>
                </li>
              ))}
            </ol>
          )}
          {antwort.hinweise.map((hinweis) => (
            <p key={hinweis} className="meldung hinweis">
              {hinweis}
            </p>
          ))}
          <p className="antwort-fuss">
            Antwort von {woher(antwort.ort, antwort.modell)} aus {antwort.gelesen}{" "}
            {antwort.gelesen === 1 ? "Fundstelle" : "Fundstellen"} · {Math.round(antwort.dauer_ms / 1000)} s ·
            Bitte an der Quelle prüfen.
          </p>
        </>
      )}
    </section>
  );
}
