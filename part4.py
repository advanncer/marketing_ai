html_part4 = r"""
        const Hero = () => (
            <div className="relative min-h-screen flex items-center justify-center pt-20 overflow-hidden">
                <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] hero-glow rounded-full blur-3xl opacity-50 pointer-events-none" />
                <div className="max-w-4xl mx-auto text-center px-6 relative z-10">
                    <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }}>
                        <Badge>AI-Driven Performance</Badge>
                    </motion.div>
                    <motion.h1 initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.4 }} className="text-5xl md:text-7xl font-extrabold tracking-tight mb-8 leading-tight">
                        Станьте <span className="gradient-text">AI-Performance</span> маркетологом
                    </motion.h1>
                    <motion.p initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.6 }} className="text-xl text-brand-gray mb-10 max-w-2xl mx-auto leading-relaxed">
                        Получите методологию и готовый «AI-комбайн» на базе n8n. Создание креативов, управление рекламой и аналитика — <span className="text-white font-medium">на полном автопилоте.</span>
                    </motion.p>
                    <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.8 }} className="flex flex-col md:flex-row gap-4 justify-center">
                        <Button primary>Забрать доступ за $9 <ArrowRight className="w-5 h-5" /></Button>
                        <Button><Play className="w-5 h-5 mr-2" /> Демо комбайна</Button>
                    </motion.div>
                </div>
            </div>
        );

        const ProductInside = () => {
            const features = [
                { icon: Zap, title: "Генерация креативов", desc: "Midjourney + GPT-4 создают 100+ баннеров за 5 минут." },
                { icon: Terminal, title: "Управление трафиком", desc: "Авто-залив кампаний через API Facebook & Google Ads." },
                { icon: BarChart3, title: "Live Аналитика", desc: "Сводные отчеты по ROI прямо в Telegram бота." },
                { icon: Layers, title: "n8n Сценарии", desc: "Готовые JSON-шаблоны. Просто импортируй и запусти." }
            ];
            return (
                <Section className="bg-[#0A0A0A]">
                    <div className="max-w-6xl mx-auto">
                        <div className="text-center mb-16">
                            <h2 className="text-3xl md:text-5xl font-bold mb-6">Ваш личный <span className="gradient-text">AI-Department</span></h2>
                            <p className="text-brand-gray text-lg">Заменяет штат из таргетолога, дизайнера и аналитика.</p>
                        </div>
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                            {features.map((f, i) => (
                                <motion.div key={i} whileHover={{ y: -5 }} className="glass-panel p-8 rounded-2xl border border-white/5 hover:border-brand-blue/30 transition-colors group">
                                    <div className="w-12 h-12 rounded-lg bg-white/5 flex items-center justify-center mb-6 group-hover:bg-brand-blue/20 transition-colors">
                                        <f.icon className="w-6 h-6 text-brand-blue" />
                                    </div>
                                    <h3 className="text-xl font-bold mb-3">{f.title}</h3>
                                    <p className="text-sm text-brand-gray leading-relaxed">{f.desc}</p>
                                </motion.div>
                            ))}
                        </div>
                    </div>
                </Section>
            );
        };
"""
