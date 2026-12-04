// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import type { CryptoInstrument, StockInstrument } from "../types/api";

export type EditableAsset = CryptoInstrument | StockInstrument;

export interface AssetEditorHandle {
  openCreate: () => void;
  openEdit: (asset?: EditableAsset | null) => void;
}
