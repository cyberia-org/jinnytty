/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./index.html", "./partials/**/*.html"],
  theme: {
    extend: {
      colors: {
        void: "#140609",
        crimson: "#240a10",
        ruby: "#f43f5e",
        scarlet: "#ef4444",
        rose: "#fb7185",
        ember: "#f97316",
      },
      fontFamily: {
        display: ["system-ui", "-apple-system", "BlinkMacSystemFont", "Segoe UI", "sans-serif"],
        mono: ["ui-monospace", "SFMono-Regular", "Menlo", "Monaco", "Consolas", "monospace"],
      },
    },
  },
  plugins: [],
};
