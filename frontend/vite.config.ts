import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// Vite の基本設定。React プラグインを有効にして TSX をビルドできるようにする。
export default defineConfig({
  plugins: [react()],
});
