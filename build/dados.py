"""Conteúdo do perfil. Edite aqui e rode `python3 build/gerar.py`.

estado: "ar" (verde, publicado) ou "obra" (âmbar, sem URL pública ainda).
url: para onde o card leva. None = card sem link.
"""

REPO = "https://github.com/camilo-hikage"

GRUPOS = ["novos", "no_ar", "codigo"]

PROJETOS = {
    "novos": [
        {
            "id": "aurora",
            "nome": "Aurora Residence",
            "desc": {
                "pt": "Experiência imobiliária de alto padrão: planta interativa e apartamento 3D sincronizados, gerados do mesmo modelo.",
                "en": "High-end real estate experience: interactive floor plan and 3D apartment in sync, generated from one model.",
            },
            "stack": "Next.js 16 · React 19 · Three.js · R3F",
            "estado": "ar",
            "url": "https://aurora-residence-ebon.vercel.app",
            "rodape": {"pt": "aurora-residence-ebon.vercel.app", "en": "aurora-residence-ebon.vercel.app"},
        },
        {
            "id": "ipe",
            "nome": "Ipê",
            "desc": {
                "pt": "Ficha de transplante do ipê com árvore 3D, raízes em raio-x e história guiada pela rolagem. Modelo de 214 MB entregue em 15,5 MB.",
                "en": "Ipê tree transplant sheet with a 3D tree, X-ray roots and a scroll-driven story. A 214 MB model shipped at 15.5 MB.",
            },
            "stack": "HTML/CSS/JS · Three.js · GLSL · meshopt",
            "estado": "ar",
            "url": "https://ipe-transplante.vercel.app",
            "rodape": {"pt": "ipe-transplante.vercel.app", "en": "ipe-transplante.vercel.app"},
        },
    ],
    "no_ar": [
        {
            "id": "florabar",
            "nome": "Flora Bar",
            "desc": {
                "pt": "Speakeasy nos Jardins, São Paulo. Visual editorial com parallax, menu e carta de vinhos.",
                "en": "Speakeasy in Jardins, São Paulo. Editorial look with parallax, food menu and wine list.",
            },
            "stack": "HTML · CSS",
            "estado": "ar",
            "url": "https://florabar.vercel.app",
            "rodape": {"pt": "florabar.vercel.app", "en": "florabar.vercel.app"},
        },
        {
            "id": "tiobar",
            "nome": "Tio Bar e Restaurante",
            "desc": {
                "pt": "Site estático com ISR. Cardápio e avaliações do Google chegam de APIs externas, sem backend próprio.",
                "en": "Static site with ISR. Menu and Google reviews come from external APIs, no backend of its own.",
            },
            "stack": "Next.js 15 · TypeScript",
            "estado": "ar",
            "url": "https://avaliacoes-seven.vercel.app",
            "rodape": {"pt": "avaliacoes-seven.vercel.app", "en": "avaliacoes-seven.vercel.app"},
        },
        {
            "id": "pargo",
            "nome": "Pargo Fish Bar",
            "desc": {
                "pt": "Drinks autorais e cozinha marítima em Ubatuba. Página única com a paleta tirada do logo.",
                "en": "Signature drinks and seafood in Ubatuba. Single page with a palette drawn from the logo.",
            },
            "stack": "HTML · CSS · JavaScript",
            "estado": "ar",
            "url": "https://pargo-fish-bar.vercel.app",
            "rodape": {"pt": "pargo-fish-bar.vercel.app", "en": "pargo-fish-bar.vercel.app"},
        },
        {
            "id": "monoquilha",
            "nome": "Monoquilha Bar n' Brunch",
            "desc": {
                "pt": "Brunch e coquetelaria na orla do Itaguá, Ubatuba. Dois temas visuais que trocam sem recarregar.",
                "en": "Brunch and cocktails on the Itaguá waterfront, Ubatuba. Two visual themes that switch with no reload.",
            },
            "stack": "HTML · CSS · JavaScript",
            "estado": "ar",
            "url": "https://monoquilha.vercel.app",
            "rodape": {"pt": "monoquilha.vercel.app", "en": "monoquilha.vercel.app"},
        },
        {
            "id": "app-cron",
            "nome": "app-cron",
            "desc": {
                "pt": "Cronômetro e timer em PWA, com fundos animados em shaders WebGL e Three.js. Funciona offline.",
                "en": "Stopwatch and timer PWA with animated WebGL shader and Three.js backgrounds. Works offline.",
            },
            "stack": "HTML · WebGL · Three.js · PWA",
            "estado": "ar",
            "url": "https://app-cron.vercel.app",
            "rodape": {"pt": "app-cron.vercel.app", "en": "app-cron.vercel.app"},
        },
        {
            "id": "portfolio",
            "nome": "Portfólio",
            "desc": {
                "pt": "Página única com hero em parallax de mouse e cena que vai do dia à noite conforme o scroll.",
                "en": "Single page with a mouse parallax hero and a scene that goes from day to night as you scroll.",
            },
            "stack": "JavaScript · parallax.js · basicScroll",
            "estado": "ar",
            "url": "https://camilo-hikage.github.io/portfolio/",
            "rodape": {"pt": "camilo-hikage.github.io/portfolio", "en": "camilo-hikage.github.io/portfolio"},
        },
    ],
    "codigo": [
        {
            "id": "habitos",
            "nome": "Hábitos",
            "desc": {
                "pt": "Rastreador de hábitos com a lógica de streak isolada e testada. Um processo Node serve API e front.",
                "en": "Habit tracker with streak logic isolated and tested. One Node process serves API and front end.",
            },
            "stack": "Node.js · TypeScript · Express · SQLite",
            "estado": "ar",
            "url": f"{REPO}/habitos",
            "rodape": {"pt": "código aberto", "en": "open source"},
        },
        {
            "id": "tms",
            "nome": "TMS para transportadora",
            "desc": {
                "pt": "Sistema de gestão em produção em um cliente: migração para PHP 8, cotação e chamados com resposta por LLM.",
                "en": "Management system live at a client: PHP 8 migration, freight quoting and tickets answered by an LLM.",
            },
            "stack": "PHP 8 · MySQL · LLM",
            "estado": "obra",
            "url": None,
            "rodape": {"pt": "cliente · código privado", "en": "client work · private code"},
        },
        {
            "id": "checklist-api",
            "nome": "checklist-api",
            "desc": {
                "pt": "API de checklists de fatoração e publicação de APIs, com SQLite nativo do Node, sem dependência nativa.",
                "en": "API for refactoring and release checklists of other APIs, on Node's native SQLite, no native deps.",
            },
            "stack": "Node.js · node:sqlite",
            "estado": "obra",
            "url": None,
            "rodape": {"pt": "código privado", "en": "private code"},
        },
    ],
}

_STACK = [
    ("Backend", ["PHP", "Laravel", "Node.js", "TypeScript", "Java"]),
    ("APIs", ["Apigee", "REST", "SOAP", "OAuth 2.0", "JWT", "AWS SNS/SQS"]),
    ("Dados", ["PostgreSQL", "PostGIS", "MySQL", "Redis", "DynamoDB"]),
    ("Front", ["React", "Inertia", "Next.js", "GSAP", "Three.js", "WebGL"]),
    ("Qualidade", ["Pest", "Playwright", "PHPStan", "Vitest", "Cucumber"]),
    ("Entrega", ["Git", "Docker", "GitHub Actions", "CI/CD"]),
]
_ROTULOS_EN = {"APIs": "APIs", "Dados": "Data", "Qualidade": "Quality", "Entrega": "Delivery"}

TEXTOS = {
    "pt": {
        "local": "SÃO PAULO, BRASIL",
        "papel": "Software engineer e arquiteto de software",
        "linha": "Full stack sênior. APIs de pagamento e sites de alto padrão.",
        "alt_header": "Camilo Hikage: software engineer e arquiteto de software, São Paulo",
        "sobre": [
            "Em TI desde 1994.",
            "PHP como base, APIs e pagamentos como especialidade,",
            "front de alto padrão como ofício paralelo.",
            "Hoje levo agentes de IA para dentro do fluxo de",
            "desenvolvimento, a caminho de IA Engineer.",
        ],
        "metricas": [
            ("30+", "anos em TI"),
            ("5+", "anos em pagamentos"),
            ("1.400", "testes no Guia"),
            ("108", "releases em 5 semanas"),
        ],
        "alt_sobre": "Sobre: em TI desde 1994, PHP, APIs de pagamento e front de alto padrão",
        "case": {
            "rotulo": "CASE · PRODUTO PRÓPRIO",
            "nome": "Guia de Transportadora",
            "desc": [
                "Diretório e cotador de frete rodoviário. O embarcador acha a",
                "transportadora por rota, vê o preço na tela e fecha o pedido.",
                "Construído sozinho, com agentes de IA no fluxo.",
            ],
            "stack": "Laravel 13 · PHP 8.5 · PostgreSQL 18 + PostGIS · React 19 · Inertia",
            "status": "no ar · guiadetransportadora.com.br",
            "numeros": [("800+", "commits"), ("108", "releases"), ("~1.400", "casos de teste")],
            "alt": "Case Guia de Transportadora: diretório e cotador de frete rodoviário, no ar",
        },
        "secoes": {
            "01": "Sobre",
            "02": "Case",
            "03": "Novos",
            "04": "No ar",
            "05": "Código e privados",
            "06": "Stack",
            "07": "Contato",
        },
        "stack": _STACK,
        "alt_stack": "Stack por área: backend, APIs, dados, front, qualidade e entrega",
        "rodape": "Bora trocar ideia.",
    },
    "en": {
        "local": "SÃO PAULO, BRAZIL",
        "papel": "Software engineer and software architect",
        "linha": "Senior full stack. Payment APIs and high-end websites.",
        "alt_header": "Camilo Hikage: software engineer and software architect, São Paulo",
        "sobre": [
            "In IT since 1994.",
            "PHP at the core, APIs and payments as a specialty,",
            "high-end front end as a parallel craft.",
            "Today I bring AI agents into the development",
            "workflow, on my way to AI Engineering.",
        ],
        "metricas": [
            ("30+", "years in IT"),
            ("5+", "years in payments"),
            ("1,400", "tests on Guia"),
            ("108", "releases in 5 weeks"),
        ],
        "alt_sobre": "About: in IT since 1994, PHP, payment APIs and high-end front end",
        "case": {
            "rotulo": "CASE · OWN PRODUCT",
            "nome": "Guia de Transportadora",
            "desc": [
                "Road freight directory and quoting platform for Brazil. Shippers",
                "find a carrier by route, see the price and place the order.",
                "Built solo, with AI agents in the workflow.",
            ],
            "stack": "Laravel 13 · PHP 8.5 · PostgreSQL 18 + PostGIS · React 19 · Inertia",
            "status": "live · guiadetransportadora.com.br",
            "numeros": [("800+", "commits"), ("108", "releases"), ("~1,400", "test cases")],
            "alt": "Case Guia de Transportadora: road freight directory and quoting platform, live",
        },
        "secoes": {
            "01": "About",
            "02": "Case",
            "03": "New",
            "04": "Live",
            "05": "Code and private work",
            "06": "Stack",
            "07": "Contact",
        },
        "stack": [(_ROTULOS_EN.get(a, a), itens) for a, itens in _STACK],
        "alt_stack": "Stack by area: backend, APIs, data, front end, quality and delivery",
        "rodape": "Let's talk.",
    },
}

CONTATO = [
    ("LinkedIn", "https://www.linkedin.com/in/camilo-hikage"),
    ("Instagram", "https://www.instagram.com/camilohikage"),
    ("E-mail", "mailto:camilo.hikage@outlook.com"),
    ("Guia de Transportadora", "https://guiadetransportadora.com.br"),
]
