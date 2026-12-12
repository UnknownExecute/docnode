import { useEffect, useState } from "react";
import type { Lenkungsaenderung } from "./typen";

type Lenke = (aenderung: Lenkungsaenderung) => void;

/** Erteilt die Freigabe oder nimmt sie zurück. `freigegeben`: Es gibt hier eine Freigabe zum Zurücknehmen. */
export function Freigabeknopf(props: { freigegeben: boolean; gesperrt: boolean; lenken: Lenke }) {
  const { freigegeben, gesperrt, lenken } = props;
  return freigegeben ? (
    <button type="button" disabled={gesperrt} onClick={() => lenken({ freigabe: "zuruecknehmen" })}>
      Freigabe zurücknehmen
    </button>
  ) : (
    <button type="button" disabled={gesperrt} onClick={() => lenken({ freigabe: "erteilen" })}>
      Freigeben
    </button>
  );
}

/** Datumsfeld mit den Knöpfen zum Setzen und Löschen des Prüfdatums. */
export function Pruefdatumsfeld(props: {
  /** Name der Datei oder des Ordners für die Beschriftung des Feldes */
  name: string;
  pruefdatum: string | null;
  gesperrt: boolean;
  lenken: Lenke;
}) {
  const { name, pruefdatum, gesperrt, lenken } = props;
  const [datum, setzeDatum] = useState(pruefdatum ?? "");

  // Nach dem Neuladen zeigt das Feld wieder, was gilt.
  useEffect(() => setzeDatum(pruefdatum ?? ""), [pruefdatum]);

  return (
    <>
      <input
        type="date"
        aria-label={`Prüfdatum für ${name}`}
        value={datum}
        onChange={(e) => setzeDatum(e.target.value)}
      />
      <button
        type="button"
        disabled={gesperrt || !datum || datum === pruefdatum}
        onClick={() => lenken({ pruefdatum: datum })}
      >
        Prüfdatum setzen
      </button>
      {pruefdatum && (
        <button type="button" disabled={gesperrt} onClick={() => lenken({ pruefdatum: "" })}>
          Prüfdatum löschen
        </button>
      )}
    </>
  );
}

/** Knöpfe für Freigabe und Prüfdatum eines Dokuments.
 *  `freigegeben` und `pruefdatum` sind die Angaben, die hier geändert werden können. */
export function Lenkungsaktionen(props: {
  name: string;
  freigegeben: boolean;
  pruefdatum: string | null;
  gesperrt: boolean;
  lenken: Lenke;
}) {
  const { name, freigegeben, pruefdatum, gesperrt, lenken } = props;
  return (
    <div className="lenkung" role="group" aria-label={`Freigabe und Prüfdatum für ${name}`}>
      <Freigabeknopf freigegeben={freigegeben} gesperrt={gesperrt} lenken={lenken} />
      <Pruefdatumsfeld name={name} pruefdatum={pruefdatum} gesperrt={gesperrt} lenken={lenken} />
    </div>
  );
}
