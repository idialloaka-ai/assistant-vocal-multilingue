/** @type {import('tailwindcss').Config} */
export default {
  content: [
    './index.html',
    './frontend/src/**/*.{js,ts,jsx,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        kasa: {
          bg: '#F6F5F3',
          sidebar: '#EFECE6',
          purple: '#EEECFE',
          purpleText: '#4F46E5',
          mint: '#E8F8F0',
          mintText: '#047857',
          mintDark: '#D1FAE5',
          slateCard: '#F4F3EF',
          accentBlack: '#0F172A',
        },
      },
      borderRadius: {
        '3xl': '24px',
        '4xl': '32px',
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      boxShadow: {
        'soft-card': '0 10px 30px -5px rgba(0, 0, 0, 0.03)',
        'floating-mic': '0 12px 28px -4px rgba(15, 23, 42, 0.35)',
      }
    },
  },
  plugins: [],
};
