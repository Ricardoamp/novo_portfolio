import re

with open('c:/Users/ricar/OneDrive/Área de Trabalho/Portfolio_Ricardo/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update 3D hover effects
old_style = '''        style.innerHTML = `
            .perspective-1000 { perspective: 1000px; }
            .group:hover .group-hover\\\\:rotate-y-12 { transform: rotateY(12deg); }
            .group:hover .group-hover\\\\:rotate-x-6 { transform: rotateX(6deg); }
            .translate-z-20 { transform: translateZ(20px); }
            .transform-style-3d { transform-style: preserve-3d; }
            .group:hover .group-hover\\\\:translate-x-4 { transform: translateX(1rem); }
            .group:hover .group-hover\\\\:-translate-y-4 { transform: translateY(-1rem); }
        `;'''

new_style = '''        style.innerHTML = `
            .perspective-1000 { perspective: 1000px; }
            .translate-z-20 { transform: translateZ(20px); }
            .transform-style-3d { transform-style: preserve-3d; }
            @media (hover: hover) {
                .group:hover .group-hover\\\\:rotate-y-12 { transform: rotateY(12deg); }
                .group:hover .group-hover\\\\:-rotate-x-6 { transform: rotateX(-6deg); }
                .group:hover .group-hover\\\\:rotate-x-6 { transform: rotateX(6deg); }
                .group:hover .group-hover\\\\:translate-x-4 { transform: translateX(1rem); }
                .group:hover .group-hover\\\\:-translate-y-4 { transform: translateY(-1rem); }
            }
        `;'''
content = content.replace(old_style, new_style)

# Fix hover prefixes
content = content.replace('hover:rotate-y-12', 'md:hover:rotate-y-12')
content = content.replace('hover:-rotate-x-6', 'md:hover:-rotate-x-6')
content = content.replace('hover:translate-z-10', 'md:hover:translate-z-10')

# 2. Add Mobile Menu
old_nav = '''    <nav class="fixed top-6 left-1/2 -translate-x-1/2 z-50 w-full max-w-4xl px-4">
        <div class="glass-panel rounded-full px-6 py-3 flex items-center justify-between shadow-2xl">
            <a href="#" class="text-xl font-bold tracking-tighter text-white">RA<span
                    class="text-brand-accent">.</span></a>
            <div class="hidden md:flex items-center gap-8">
                <a href="#sobre-v2" class="nav-link">Sobre</a>
                <a href="#skills" class="nav-link">Ferramentas</a>
                <a href="#projetos" class="nav-link">Projetos</a>
                <a href="#experiencia" class="nav-link">Experiência</a>
                <a href="#formacao" class="nav-link">Certificações</a>
            </div>

        </div>
    </nav>'''

new_nav = '''    <nav class="fixed top-6 left-1/2 -translate-x-1/2 z-50 w-full max-w-4xl px-4">
        <div class="glass-panel rounded-[2rem] px-6 py-3 flex flex-col md:flex-row md:items-center justify-between shadow-2xl transition-all duration-300" id="nav-container">
            <div class="flex items-center justify-between w-full md:w-auto">
                <a href="#" class="text-xl font-bold tracking-tighter text-white">RA<span
                        class="text-brand-accent">.</span></a>
                <button id="mobile-menu-btn" class="md:hidden text-white focus:outline-none p-1 flex items-center justify-center">
                    <iconify-icon icon="solar:hamburger-menu-bold" class="text-2xl"></iconify-icon>
                </button>
            </div>
            <div id="mobile-menu" class="hidden md:flex flex-col md:flex-row items-center gap-4 md:gap-8 mt-4 md:mt-0 pb-2 md:pb-0">
                <a href="#sobre-v2" class="nav-link">Sobre</a>
                <a href="#skills" class="nav-link">Ferramentas</a>
                <a href="#projetos" class="nav-link">Projetos</a>
                <a href="#experiencia" class="nav-link">Experiência</a>
                <a href="#formacao" class="nav-link">Certificações</a>
            </div>
        </div>
    </nav>

    <script>
        document.addEventListener('DOMContentLoaded', () => {
            const btn = document.getElementById('mobile-menu-btn');
            const menu = document.getElementById('mobile-menu');
            const links = menu.querySelectorAll('a');

            const toggleMenu = () => {
                if (window.innerWidth < 768) {
                    menu.classList.toggle('hidden');
                    menu.classList.toggle('flex');
                }
            };

            btn.addEventListener('click', toggleMenu);
            links.forEach(link => {
                link.addEventListener('click', toggleMenu);
            });
        });
    </script>'''
content = content.replace(old_nav, new_nav)

# 3. Replace paddings for mobile
content = re.sub(r'\bp-12\b', 'p-6 md:p-12', content)
content = re.sub(r'\bp-10\b', 'p-6 md:p-10', content)
content = re.sub(r'\bp-8\b', 'p-6 md:p-8', content)

# 4. Hero section adjustments
content = content.replace('text-6xl md:text-8xl', 'text-5xl md:text-8xl')
content = content.replace('rounded-[4rem]', 'rounded-3xl md:rounded-[4rem]')
content = content.replace('rounded-[3.5rem]', 'rounded-3xl md:rounded-[3.5rem]')
content = content.replace('rounded-[2.5rem]', 'rounded-3xl md:rounded-[2.5rem]')

with open('c:/Users/ricar/OneDrive/Área de Trabalho/Portfolio_Ricardo/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Success')
