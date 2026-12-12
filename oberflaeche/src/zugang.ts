import { createContext, useContext } from "react";
import type { Ich } from "./typen";

// Einzelplatz: keine Anmeldung, alles erlaubt.
export const EINZELPLATZ: Ich = { firmenbetrieb: false, angemeldet: true, name: null, verwalter: true };

export const ZugangKontext = createContext<Ich>(EINZELPLATZ);

export const useIch = () => useContext(ZugangKontext);
