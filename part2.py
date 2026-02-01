html_part2 = r"""
    <!-- React, ReactDOM, Framer Motion, Lucide via Import Map -->
    <script type="importmap">
    {
        "imports": {
            "react": "https://esm.sh/react@18.2.0",
            "react-dom/client": "https://esm.sh/react-dom@18.2.0/client",
            "framer-motion": "https://esm.sh/framer-motion@10.12.16",
            "lucide-react": "https://esm.sh/lucide-react@0.263.1"
        }
    }
    </script>
    <script type="module" src="https://esm.sh/run"></script>
    <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
    <style>
        body { background-color: #0A0A0A; color: white; overflow-x: hidden; }
        .glass-panel { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(10px); border: 1px solid rgba(255, 255, 255, 0.05); }
        .gradient-text { background: linear-gradient(to right, #3B82F6, #A855F7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .hero-glow { background: radial-gradient(circle at center, rgba(59, 130, 246, 0.15) 0%, rgba(10, 10, 10, 0) 70%); }
    </style>
</head>
<body>
    <div id="root"></div>
    <script type="text/babel" data-type="module">
        import React, { useState, useEffect } from "react";
        import { createRoot } from "react-dom/client";
        import { motion, AnimatePresence } from "framer-motion";
        import { Bot, Zap, BarChart3, Layers, CheckCircle2, Play, Clock, ShieldCheck, ArrowRight, Terminal, Users, BrainCircuit } from "lucide-react";
"""
