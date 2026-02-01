html_part1 = r"""<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI-Marketing & Automation Course</title>
    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    fontFamily: { sans: ["Inter", "sans-serif"] },
                    colors: { brand: { dark: "#0A0A0A", blue: "#3B82F6", purple: "#A855F7", gray: "#94A3B8" } },
                    animation: { "pulse-glow": "pulse-glow 2s cubic-bezier(0.4, 0, 0.6, 1) infinite" },
                    keyframes: {
                        "pulse-glow": {
                            "0%, 100%": { opacity: 1, boxShadow: "0 0 20px rgba(59, 130, 246, 0.5)" },
                            "50%": { opacity: .8, boxShadow: "0 0 10px rgba(168, 85, 247, 0.5)" },
                        }
                    }
                }
            }
        }
    </script>
"""
