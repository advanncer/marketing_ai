/** @type {import("tailwindcss").Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      fontFamily: {
        sans: ["Inter", "sans-serif"],
      },
      colors: {
        brand: {
          dark: "#0A0A0A",
          blue: "#3B82F6",
          purple: "#A855F7",
          gray: "#94A3B8",
        }
      },
      animation: {
        "pulse-glow": "pulse-glow 2s cubic-bezier(0.4, 0, 0.6, 1) infinite",
      },
      keyframes: {
        "pulse-glow": {
          "0%, 100%": { opacity: 1, boxShadow: "0 0 20px rgba(59, 130, 246, 0.5)" },
          "50%": { opacity: .8, boxShadow: "0 0 10px rgba(168, 85, 247, 0.5)" },
        }
      }
    },
  },
  plugins: [],
}
