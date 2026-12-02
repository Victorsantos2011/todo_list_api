# paleta de cores

|Cor                      | codigo HEX    |  titulo da cor  |
|---|---|---|
|laranja muito escuro     | #ff5700     |  primary dark 2 |
|laranja escuro           | #e19f7d     |  primary dark   |
|laranja claro            | #f6c9b3     |  primary        |
!laranja claro 2          | #f9f5ec     |  primary 
|turquesa escuro          | #4e7671     |  secondary dark |
|turquesa claro           | #7c9b97     |  secondary      |

# Paleta de Cores

A identidade visual do projeto utiliza uma paleta de cores definida para garantir **consistência, hierarquia visual e reconhecimento da marca** em todas as telas da aplicação.

A paleta está organizada em:

- Cores principais da marca
- Cores secundárias
- Cores neutras
- Cores de estado
- Tokens semânticos
- Regras de utilização

---

## 1. Cores Principais

As cores principais representam a identidade visual da marca e devem ser utilizadas nos elementos mais importantes da interface.

| Cor | HEX | Token | Uso |
|---|---|---|---|
| Cor Principal | `#000000` | `primary` | Ações principais e elementos de destaque |
| Cor Principal Escura | `#000000` | `primary-dark` | Hover, foco e estados pressionados |
| Cor Secundária | `#000000` | `secondary` | Ações secundárias e elementos de apoio |
| Cor Secundária Escura | `#000000` | `secondary-dark` | Hover e estados ativos |

---

## 2. Cores Neutras

As cores neutras são utilizadas para estruturar a interface e criar hierarquia entre fundos, cards, textos e bordas.

| Cor | HEX | Token | Uso |
|---|---|---|---|
| Background | `#000000` | `background` | Fundo principal da aplicação |
| Surface | `#000000` | `surface` | Cards, painéis e áreas de conteúdo |
| Surface Raised | `#000000` | `surface-raised` | Modais, dropdowns e elementos elevados |
| Texto Principal | `#000000` | `on-surface` | Títulos e textos principais |
| Texto Secundário | `#000000` | `on-surface-muted` | Descrições e informações secundárias |
| Outline | `#000000` | `outline` | Bordas e divisores |

---

## 3. Cores de Estado

As cores de estado comunicam situações específicas para o usuário.

| Estado | HEX | Token | Uso |
|---|---|---|---|
| Sucesso | `#000000` | `success` | Operações realizadas com sucesso |
| Atenção | `#000000` | `warning` | Alertas e situações que exigem atenção |
| Erro | `#000000` | `danger` | Erros e ações destrutivas |
| Destaque | `#000000` | `accent` | Informações ou elementos de destaque |

---

## 4. Tokens de Design

Os componentes da interface devem utilizar **tokens semânticos** em vez de valores HEX diretamente.

Isso facilita a manutenção do projeto e permite alterar a identidade visual sem precisar modificar todos os componentes individualmente.

```css
:root {

  /* ================================
     CORES DE FUNDO E SUPERFÍCIE
     ================================ */

  --background: #000000;
  --surface: #000000;
  --surface-raised: #000000;


  /* ================================
     TEXTOS E CONTRASTES
     ================================ */

  --on-surface: #000000;
  --on-surface-muted: #000000;
  --outline: #000000;


  /* ================================
     CORES DA MARCA
     ================================ */

  --primary: #000000;
  --primary-dark: #000000;

  --secondary: #000000;
  --secondary-dark: #000000;


  /* ================================
     CORES DE DESTAQUE E ESTADOS
     ================================ */

  --accent: #000000;

  --success: #000000;
  --warning: #000000;
  --danger: #000000;


  /* ================================
     CORES DE TEXTO
     ================================ */

  --text-heading: var(--on-surface);
  --text-body: var(--on-surface);
  --text-muted: var(--on-surface-muted);
  --text-inverse: var(--surface-raised);

  --text-link: var(--primary-dark);
  --text-link-hover: var(--primary);


  /* ================================
     SUPERFÍCIES
     ================================ */

  --surface-page: var(--background);
  --surface-card: var(--surface);
  --surface-sunken: var(--background);


  /* ================================
     BORDAS
     ================================ */

  --border-subtle: var(--outline);
  --border-default: var(--outline);


  /* ================================
     ACENTOS
     ================================ */

  --accent-primary: var(--primary);
  --accent-primary-hover: var(--primary-dark);

  --accent-secondary: var(--secondary);
  --accent-secondary-hover: var(--secondary-dark);


  /* ================================
     ACESSIBILIDADE
     ================================ */
}
```
# Tipografia

## Fontes utilizadas

- Nunito Sans
- Fredoka
- Open Sans

# Responsividade

- Tablet: 768px
- Celular: 1024px

# Efeitos/ Animação

    --radius-clay-sm: 16px;-    
    --radius-clay-md: 24px;
    --radius-clay-lg: 32px;
    --radius-clay-full: 999px;

    --radius-sm: var(--radius-clay-sm);
    --radius-md: var(--radius-clay-md);
    --radius-lg: var(--radius-clay-lg);
    --radius-pill: var(--radius-clay-full);

    --shadow-clay-sm: -4px -4px -8px rgba(255,255,255,0.7), 4px 4px 8px rgba(174,141,112, 0.25);
    --shadow-clay-md: -8px -8px -12px rgba(255,255,255,0.7), 8px 8px 12px rgba(174,141,112, 0.25);
    --shadow-clay-lg: -12px -12px -32px rgba(255,255,255,0.7), 12px 12px 32px rgba(174,141,112, 0.25);

    --shadow-sm: var(--shadow-clay-sm);
    --shadow-md: var(--shadow-clay-md);
    --shadow-lg: var(--shadow-clay-lg);

    --ease-standard: cubic-bezier(0.4,0,0.2,1);
    --ease-out: cubic-bezier(0,0,0.2,1);
    --duration-fast: 150ms;
    --duration-base: 200ms;
    --duration-slow: 300ms;

*{box-sizing: border-box;}

body {background: var(--surface-page);
    color: var(--text-link);
    font-family: var(--font-body);
    margin: 0;
}

a{
    color: var(--text-link-hover);
    text-decoration: none;
    font-weight: var(--weight-semibold)
}

a:hover{
    color: var(--text-link-hover);
} 

# Espaçamento

    --space-1:4px;
    --space-2:8px;
    --space-3:12px;
    --space-4:16px;
    --space-5:20px;
    --space-6:24px;
    --space-7:28px;
    --space-8:32px;
    --space-9:36px;
    --space-10:40px;
    --space-11:44px;
    --space-12:48px;
    --space-13:52px;
    --space-14:56px;
    --space-15:60px;
    --space-16:64px;
    --space-17:68px;
    --space-18:72px;
    --space-19:76px;
    --space-20:80px;
    --container-max:1200px;
    --container-narrow:600px;

# Barra de Rolagem

*{
    scrollbar-width: thin;
    scrollbar-color: var(--on-surface-muted) transparent;
}

*::-webkit-scrollbar{
    width: var(--space-2);
    height: var(--space-2);
}

*::-webkit-scrollbar-track{
    background: var(--on-surface-muted);
    border-radius: var(--radius-pill);
}

*::-webkit-scrollbar-thumb:hover{
    background: var(--on-surface);
}


