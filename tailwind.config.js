/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./index.html", "./partials/**/*.html"],
  theme: {
    extend: {
      colors: {
        void: "#070b16",
        arctic: "#0f172a",
        ice: "#38bdf8",
        aurora: "#a78bfa",
        coral: "#fb7185",
      },
      fontFamily: {
        display: ["system-ui", "-apple-system", "BlinkMacSystemFont", "Segoe UI", "sans-serif"],
        mono: ["ui-monospace", "SFMono-Regular", "Menlo", "Monaco", "Consolas", "monospace"],
      },
    },
  },
  plugins: [],
};
