html_part6 = r"""
        const Pricing = () => {
            const [timeLeft, setTimeLeft] = useState({ h: 23, m: 59, s: 59 });
            useEffect(() => {
                const timer = setInterval(() => {
                    setTimeLeft(prev => {
                        if (prev.s > 0) return { ...prev, s: prev.s - 1 };
                        if (prev.m > 0) return { ...prev, m: prev.m - 1, s: 59 };
                        if (prev.h > 0) return { ...prev, h: prev.h - 1, m: 59, s: 59 };
                        return prev;
                    });
                }, 1000);
                return () => clearInterval(timer);
            }, []);
            return (
                <Section className="relative overflow-hidden">
                    <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-brand-purple/20 rounded-full blur-[100px] pointer-events-none" />
                    <div className="max-w-3xl mx-auto text-center relative z-10">
                        <div className="glass-panel rounded-3xl p-10 md:p-16 border border-brand-blue/30 shadow-[0_0_50px_rgba(59,130,246,0.15)]">
                            <h2 className="text-3xl font-bold mb-8">Специальное предложение</h2>
                            <div className="flex justify-center items-end gap-4 mb-6">
                                <span className="text-2xl text-brand-gray line-through decoration-red-500 decoration-2">$300</span>
                                <span className="text-7xl font-extrabold text-white tracking-tighter">$9</span>
                            </div>
                            <div className="flex justify-center gap-2 mb-8 text-brand-gray">
                                <Clock size={20} />
                                <span>Предложение действует: {timeLeft.h}:{String(timeLeft.m).padStart(2, "0")}:{String(timeLeft.s).padStart(2, "0")}</span>
                            </div>
                            <p className="mb-10 text-lg">Это не опечатка. Моя цель — создать самое крупное комьюнити AI-маркетологов. Вы получаете курс + настроенный инструментарий по цене двух чашек кофе.</p>
                            <Button primary className="w-full text-xl py-6 animate-pulse-glow">Получить доступ сейчас</Button>
                            <p className="mt-4 text-xs text-brand-gray flex justify-center items-center gap-2"><ShieldCheck size={14} /> Гарантия безопасной оплаты</p>
                        </div>
                    </div>
                </Section>
            );
        };

        const Footer = () => (
            <footer className="border-t border-white/5 py-12 bg-[#050505] text-center text-sm text-brand-gray">
                <div className="max-w-7xl mx-auto px-6 flex flex-col md:flex-row justify-between items-center gap-6">
                    <div className="font-bold text-white flex items-center gap-2"><BrainCircuit size={16} /> AI-Marketing</div>
                    <div className="flex gap-6">
                        <a href="#" className="hover:text-white transition-colors">Telegram</a>
                        <a href="#" className="hover:text-white transition-colors">Instagram</a>
                        <a href="#" className="hover:text-white transition-colors">YouTube</a>
                    </div>
                    <div className="flex gap-6">
                        <a href="#" className="hover:text-white transition-colors">Политика конфиденциальности</a>
                        <a href="#" className="hover:text-white transition-colors">Оферта</a>
                    </div>
                </div>
            </footer>
        );

        const App = () => {
            return (
                <div className="min-h-screen text-white font-sans selection:bg-brand-blue selection:text-white">
                    <Navbar />
                    <Hero />
                    <ProductInside />
                    <Program />
                    <Author />
                    <Pricing />
                    <Footer />
                </div>
            );
        };
        const root = createRoot(document.getElementById("root"));
        root.render(<App />);
    </script>
</body>
</html>
"""
