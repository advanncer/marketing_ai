html_part5 = r"""
        const Program = () => (
            <Section>
                <div className="max-w-4xl mx-auto">
                    <h2 className="text-4xl font-bold mb-16 text-center">Программа курса</h2>
                    <div className="space-y-8 relative before:absolute before:left-[19px] md:before:left-1/2 before:top-0 before:h-full before:w-[2px] before:bg-white/10">
                        {[
                            { step: "01", title: "Стратегия ИИ-маркетинга", desc: "Фундамент. Как мыслить алгоритмами, а не гипотезами." },
                            { step: "02", title: "AI-Production", desc: "Генерация визуалов и копирайтинга неотличимого от ручного." },
                            { step: "03", title: "Техническая связка (n8n)", desc: "Сборка вашего комбайна. Интеграции без кода." },
                            { step: "04", title: "Масштабирование и ROI", desc: "Как управлять бюджетами от $10k на автопилоте." }
                        ].map((item, i) => (
                            <motion.div key={i} initial={{ opacity: 0, x: i % 2 === 0 ? -50 : 50 }} whileInView={{ opacity: 1, x: 0 }} viewport={{ once: true }} className={`flex flex-col md:flex-row items-center gap-8 ${i % 2 !== 0 ? "md:flex-row-reverse" : ""}`}>
                                <div className="w-10 h-10 rounded-full bg-brand-blue flex items-center justify-center font-bold relative z-10 shadow-[0_0_15px_rgba(59,130,246,0.5)]">{item.step}</div>
                                <div className={`glass-panel p-6 rounded-xl flex-1 w-full border-l-4 border-l-brand-blue`}>
                                    <h3 className="text-xl font-bold mb-2">{item.title}</h3>
                                    <p className="text-brand-gray">{item.desc}</p>
                                </div>
                                <div className="hidden md:block flex-1"></div>
                            </motion.div>
                        ))}
                    </div>
                </div>
            </Section>
        );

        const Author = () => (
            <Section className="bg-[#0A0A0A]">
                <div className="max-w-5xl mx-auto glass-panel rounded-3xl p-8 md:p-12 border border-white/5 flex flex-col md:flex-row gap-12 items-center">
                    <div className="w-full md:w-1/3">
                        <div className="aspect-[3/4] rounded-2xl bg-gradient-to-br from-gray-800 to-black overflow-hidden relative">
                            <div className="absolute inset-0 flex items-center justify-center text-brand-gray opacity-20"><Users size={64} /></div>
                            <img src="https://source.unsplash.com/random/400x600?man,business" alt="Илья Елизбарашвили" className="object-cover w-full h-full opacity-60 mix-blend-overlay hover:opacity-80 transition-opacity" />
                        </div>
                    </div>
                    <div className="w-full md:w-2/3">
                        <Badge>CMO & EdTech Expert</Badge>
                        <h2 className="text-3xl md:text-4xl font-bold mb-6">Опыт, отлитый в автоматизацию</h2>
                        <p className="text-brand-gray mb-6 leading-relaxed">
                            Я Илья Елизбарашвили, CMO в EdTech и маркетолог с 10-летним стажем. 
                            За моими плечами управление бюджетами свыше <span className="text-white">$1,000,000</span> и 
                            генерация 30,000+ лидов. Я работал в Finance, Ecommerce, Gambling.
                        </p>
                        <p className="text-brand-gray mb-8">Сегодня я не просто учу маркетингу — я передаю вам систему, которая исключает человеческий фактор.</p>
                        <blockquote className="border-l-2 border-brand-purple pl-6 italic text-lg text-white/80">
                            «Этот курс — то, что я мечтал получить в начале пути. Вместо хаоса инструментов — четкий алгоритм и личный сервер, который работает за вас».
                        </blockquote>
                    </div>
                </div>
            </Section>
        );
"""
