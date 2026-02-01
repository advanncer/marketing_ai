import React, { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { 
    Bot, 
    Zap, 
    BarChart3, 
    Layers, 
    CheckCircle2, 
    Play, 
    Clock, 
    ShieldCheck, 
    ArrowRight, 
    Terminal, 
    Users, 
    BrainCircuit 
} from "lucide-react";

const Button = ({ children, primary = false, className = "", ...props }) => (
    <motion.button
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        className={`px-8 py-4 rounded-full font-bold text-lg transition-all duration-300 flex items-center justify-center gap-2 ${
            primary 
            ? "bg-gradient-to-r from-brand-blue to-brand-purple text-white shadow-[0_0_20px_rgba(59,130,246,0.5)] hover:shadow-[0_0_30px_rgba(168,85,247,0.6)]" 
            : "glass-panel text-white hover:bg-white/10"
        } ${className}`}
        {...props}
    >
        {children}
    </motion.button>
);

const Section = ({ children, className = "" }) => (
    <motion.section 
        initial={{ opacity: 0, y: 50 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, margin: "-100px" }}
        transition={{ duration: 0.8 }}
        className={`py-20 px-6 relative z-10 ${className}`}
    >
        {children}
    </motion.section>
);

const Badge = ({ children }) => (
    <div className="inline-flex items-center px-3 py-1 rounded-full border border-brand-blue/30 bg-brand-blue/10 text-brand-blue text-sm font-medium mb-6 backdrop-blur-sm">
        <span className="w-2 h-2 rounded-full bg-brand-blue mr-2 animate-pulse"></span>
        {children}
    </div>
);

const Navbar = () => (
    <nav className="fixed top-0 left-0 right-0 z-50 glass-panel border-b-0 border-b-white/5 bg-[#0A0A0A]/80 backdrop-blur-md">
        <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
            <div className="text-xl font-bold tracking-tighter flex items-center gap-2">
                <BrainCircuit className="text-brand-blue" />
                <span>AI<span className="text-brand-gray font-light">Marketing</span></span>
            </div>
            <Button primary className="!py-2 !px-6 text-sm !shadow-none">Забрать за $9</Button>
        </div>
    </nav>
);

const Hero = () => (
    <div className="relative min-h-screen flex items-center justify-center pt-20 overflow-hidden">
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] hero-glow rounded-full blur-3xl opacity-50 pointer-events-none" />
        
        <div className="max-w-4xl mx-auto text-center px-6 relative z-10">
            <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.2 }}
            >
                <Badge>AI-Driven Performance</Badge>
            </motion.div>
            
            <motion.h1 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.4 }}
                className="text-5xl md:text-7xl font-extrabold tracking-tight mb-8 leading-tight"
            >
                Станьте <span className="gradient-text">AI-Performance</span> маркетологом
            </motion.h1>

            <motion.p 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.6 }}
                className="text-xl text-brand-gray mb-10 max-w-2xl mx-auto leading-relaxed"
            >
                Получите методологию и готовый «AI-комбайн» на базе n8n. 
                Создание креативов, управление рекламой и аналитика — <span className="text-white font-medium">на полном автопилоте.</span>
            </motion.p>

            <motion.div 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.8 }}
                className="flex flex-col md:flex-row gap-4 justify-center"
            >
                <Button primary>
                    Забрать доступ за $9 <ArrowRight className="w-5 h-5" />
                </Button>
                <Button>
                    <Play className="w-5 h-5 mr-2" /> Демо комбайна
                </Button>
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
                        <motion.div 
                            key={i}
                            whileHover={{ y: -5 }}
                            className="glass-panel p-8 rounded-2xl border border-white/5 hover:border-brand-blue/30 transition-colors group"
                        >
                            <div className="w-12 h-12 rounded-lg bg-white/5 flex items-center justify-center mb-6 group-hover:bg-brand-blue/20 transition-colors">
                                <f.icon className="w-6 h-6 text-brand-blue" />
                            </div>
                            <h3 className="text-xl font-bold mb-3">{f.title}</h3>
                            <p className="text-sm text-brand-gray leading-relaxed">{f.desc}</p>
                        </motion.div>
                    ))}
                </div>

                {/* Visual Code Representation */}
                <div className="mt-12 glass-panel rounded-xl overflow-hidden border border-white/10 relative">
                    <div className="absolute top-0 left-0 w-full h-8 bg-black/50 flex items-center px-4 gap-2">
                        <div className="w-3 h-3 rounded-full bg-red-500"></div>
                        <div className="w-3 h-3 rounded-full bg-yellow-500"></div>
                        <div className="w-3 h-3 rounded-full bg-green-500"></div>
                    </div>
                    <div className="p-8 pt-12 font-mono text-sm text-brand-gray overflow-x-auto">
                        <p><span className="text-purple-400">const</span> <span className="text-blue-400">marketingSystem</span> = <span className="text-purple-400">async</span> () => {`{`}</p>
                        <p className="pl-4"><span className="text-purple-400">await</span> ai.generateCreatives({`{`} quantity: <span className="text-green-400">100</span> {`}`});</p>
                        <p className="pl-4"><span className="text-purple-400">const</span> campaigns = <span className="text-purple-400">await</span> ads.launch({`{`} budget: <span className="text-green-400">"auto"</span> {`}`});</p>
                        <p className="pl-4"><span className="text-purple-400">if</span> (campaigns.roi > <span className="text-green-400">300%</span>) {`{`}</p>
                        <p className="pl-8">notify.telegram(<span className="text-green-400">"Profit detected! Scaling..."</span>);</p>
                        <p className="pl-4">{`}`}</p>
                        <p>{`}`}</p>
                    </div>
                </div>
            </div>
        </Section>
    );
};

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
                    <motion.div 
                        key={i}
                        initial={{ opacity: 0, x: i % 2 === 0 ? -50 : 50 }}
                        whileInView={{ opacity: 1, x: 0 }}
                        viewport={{ once: true }}
                        className={`flex flex-col md:flex-row items-center gap-8 ${i % 2 !== 0 ? "md:flex-row-reverse" : ""}`}
                    >
                        <div className="w-10 h-10 rounded-full bg-brand-blue flex items-center justify-center font-bold relative z-10 shadow-[0_0_15px_rgba(59,130,246,0.5)]">
                            {item.step}
                        </div>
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
                    <div className="absolute inset-0 flex items-center justify-center text-brand-gray opacity-20">
                        <Users size={64} />
                    </div>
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
                <p className="text-brand-gray mb-8">
                    Сегодня я не просто учу маркетингу — я передаю вам систему, которая исключает человеческий фактор.
                </p>
                <blockquote className="border-l-2 border-brand-purple pl-6 italic text-lg text-white/80">
                    «Этот курс — то, что я мечтал получить в начале пути. Вместо хаоса инструментов — четкий алгоритм и личный сервер, который работает за вас».
                </blockquote>
            </div>
        </div>
    </Section>
);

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
                        <span className="text-2xl text-brand-gray line-through decoration-red-500 decoration-2">
                            $300
                        </span>
                        <span className="text-7xl font-extrabold text-white tracking-tighter">
                            $9
                        </span>
                    </div>

                    <div className="flex justify-center gap-2 mb-8 text-brand-gray">
                        <Clock size={20} />
                        <span>Предложение действует: {timeLeft.h}:{String(timeLeft.m).padStart(2, "0")}:{String(timeLeft.s).padStart(2, "0")}</span>
                    </div>

                    <p className="mb-10 text-lg">
                        Это не опечатка. Моя цель — создать самое крупное комьюнити AI-маркетологов. 
                        Вы получаете курс + настроенный инструментарий по цене двух чашек кофе.
                    </p>

                    <Button primary className="w-full text-xl py-6 animate-pulse-glow">
                        Получить доступ сейчас
                    </Button>
                    
                    <p className="mt-4 text-xs text-brand-gray flex justify-center items-center gap-2">
                        <ShieldCheck size={14} /> Гарантия безопасной оплаты
                    </p>
                </div>
            </div>
        </Section>
    );
};

const Footer = () => (
    <footer className="border-t border-white/5 py-12 bg-[#050505] text-center text-sm text-brand-gray">
        <div className="max-w-7xl mx-auto px-6 flex flex-col md:flex-row justify-between items-center gap-6">
            <div className="font-bold text-white flex items-center gap-2">
                <BrainCircuit size={16} /> AI-Marketing
            </div>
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

export default App;
