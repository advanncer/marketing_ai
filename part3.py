html_part3 = r"""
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
"""
