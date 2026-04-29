/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        cockpit: {
          bg: "#07090d",
          panel: "#0f141b",
          line: "#1c2430",
          accent: "#22d3ee",
          warn: "#facc15",
          danger: "#ef4444",
          text: "#e2e8f0",
          dim: "#64748b",
        },
      },
      fontFamily: {
        mono: ["JetBrains Mono", "Menlo", "monospace"],
      },
    },
  },
  plugins: [],
};
