// teste

const API_URL = ''; // Deixar a URL vazia faz o JavaScript usar o mesmo endereço da página
const TOKEN_KEY = 'pinkmercado_token';
const USER_KEY = 'pinkmercado_user';

let carrinho = [];
let tdsprod = [];

const IMAGENS_PRODUTOS = {
    1: 'https://www.gulfdeals.com/cdn/shop/files/Untitled_design_6_9987fbbd-94e3-4bcf-92a0-4b7de067cc66_1024x.png?v=1730895436',
    2: 'https://www.oficinadanet.com.br/imagens/obj_item/1909/dell-i3520wadl1010bts.jpg',
    3: 'https://gbarbosa.vtexassets.com/arquivos/ids/234920/655cac5f3ccb107f03c54b3c.jpg?v=638361690589730000',
    4: 'https://a-static.mlcdn.com.br/w/600/h/600/monitor-ultrawide-lg-29wl500-b-29-full-hd-ips-led-hdmi-freesync/magazineluiza/232283500/5a00c42906f8f9b8ba4d00672f84a4ba.jpg',
    5: 'https://redragon.com/cdn/shop/files/RedragonK671104-KeyMechanicalGamingKeyboard.png?v=1751281460&width=1000',
    6: 'https://resource.logitechg.com/content/dam/gaming/en/products/refreshed-g203/2025-update/g203-mouse-3qtr-high-back-angle-black-gallery-7.png',
    7: 'https://welaxhome.com/cdn/shop/files/lc5bz_6.webp?v=1779161627&width=1920',
    8: 'https://mobileimages.lowes.com/productimages/39a55d5f-53f8-4baa-b117-6ef697c99e2e/86368398.jpeg?size=pdhz',
    9: 'https://uk.hyperx.com/cdn/shop/files/hyperx_cloud_ii_red_1_main.jpg?v=1770037214',
    10: 'https://down-ph.img.susercontent.com/file/3ee9ab5bb45460480d8599b2748f3804',
    11: 'https://img.ep-cdn.com/i/500/500/xw/xwrjgqmetzubodcfphik/kingston-1tb-m-2-nvme-snv2s-1000g-ssd-nv2-series-ssd-hard-disk-cene.jpg'
};

function getToken() {
    return localStorage.getItem(TOKEN_KEY);
}

function salvarSessao(token, email) {
    localStorage.setItem(TOKEN_KEY, token);
    if (email) {
        localStorage.setItem(USER_KEY, email);
    }
    atualizarInterfaceAuth();
}

function limparSessao() {
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USER_KEY);
    atualizarInterfaceAuth();
}

function atualizarInterfaceAuth() {
    const autenticado = Boolean(getToken());
    const emailUsuario = localStorage.getItem(USER_KEY) || '';

    const openAuthModalBtn = document.getElementById('openAuthModalBtn');
    const userBadge = document.getElementById('userBadge');
    const openProdutoModalBtn = document.getElementById('openProdutoModalBtn');
    const logoutBtn = document.getElementById('logoutBtn');

    if (openAuthModalBtn) {
        openAuthModalBtn.classList.toggle('hidden', autenticado);
    }
    if (userBadge) {
        userBadge.textContent = autenticado ? `Olá, ${emailUsuario || 'usuário'}` : '';
        userBadge.classList.toggle('hidden', !autenticado);
    }
    if (openProdutoModalBtn) {
        openProdutoModalBtn.classList.toggle('hidden', !autenticado);
    }
    if (logoutBtn) {
        logoutBtn.classList.toggle('hidden', !autenticado);
    }
}

function abrirModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) modal.classList.remove('hidden');
}

function fecharModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) modal.classList.add('hidden');
}

function alternarAbaAuth(modo) {
    const tabLoginBtn = document.getElementById('tabLoginBtn');
    const tabLogonBtn = document.getElementById('tabLogonBtn');
    const loginForm = document.getElementById('loginForm');
    const logonForm = document.getElementById('logonForm');
    const authFeedback = document.getElementById('authFeedback');

    const isLogin = modo === 'login';
    tabLoginBtn?.classList.toggle('active', isLogin);
    tabLogonBtn?.classList.toggle('active', !isLogin);
    loginForm?.classList.toggle('hidden', !isLogin);
    logonForm?.classList.toggle('hidden', isLogin);
    if (authFeedback) authFeedback.textContent = '';
}

document.addEventListener('DOMContentLoaded', () => {
    atualizarInterfaceAuth();
    carregarProdutos();

    const searchForm = document.getElementById('searchForm');
    const searchInput = document.getElementById('searchInput');

    if (searchForm && searchInput) {
        searchForm.addEventListener('submit', async (evento) => {
            evento.preventDefault(); // assim o form não recarrega a página

            const termoBruto = searchInput.value.trim();

            // Se começar com '@', busca usuários na rota /users
            if (termoBruto.startsWith('@')) {
                const usernameBusca = termoBruto.slice(1).trim().toLocaleLowerCase('pt-BR');
                await buscarERenderizarUsuarios(usernameBusca);
                return;
            }

            // Pesquisa de produtos via back-end (/produtos?busca=...)
            await carregarProdutos(termoBruto);
        });
    }

    // Controles do modal de Login / Logon
    document.getElementById('openAuthModalBtn')?.addEventListener('click', () => {
        alternarAbaAuth('login');
        abrirModal('authModal');
    });
    document.getElementById('closeAuthModalBtn')?.addEventListener('click', () => {
        fecharModal('authModal');
    });
    document.getElementById('tabLoginBtn')?.addEventListener('click', () => {
        alternarAbaAuth('login');
    });
    document.getElementById('tabLogonBtn')?.addEventListener('click', () => {
        alternarAbaAuth('logon');
    });

    // Submit Login
    document.getElementById('loginForm')?.addEventListener('submit', async (evento) => {
        evento.preventDefault();
        const feedback = document.getElementById('authFeedback');
        const email = document.getElementById('loginEmail').value.trim();
        const password = document.getElementById('loginPassword').value;

        try {
            const response = await fetch(`${API_URL}/autenticacao/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, password })
            });

            const data = await response.json().catch(() => ({}));

            if (response.status === 429) {
                if (feedback) feedback.textContent = 'Muitas tentativas. Aguarde um minuto e tente novamente.';
                return;
            }

            if (!response.ok || !data.token) {
                if (feedback) feedback.textContent = data.msg || 'Credenciais inválidas.';
                return;
            }

            salvarSessao(data.token, email);
            evento.target.reset();
            fecharModal('authModal');
        } catch (erro) {
            console.error('Erro no login:', erro);
            if (feedback) feedback.textContent = 'Erro de conexão ao tentar entrar.';
        }
    });

    // Submit Logon
    document.getElementById('logonForm')?.addEventListener('submit', async (evento) => {
        evento.preventDefault();
        const feedback = document.getElementById('authFeedback');
        const username = document.getElementById('logonUsername').value.trim();
        const email = document.getElementById('logonEmail').value.trim();
        const password = document.getElementById('logonPassword').value;

        try {
            const response = await fetch(`${API_URL}/autenticacao/logon`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, email, password })
            });

            const data = await response.json().catch(() => ({}));

            if (response.status === 429) {
                if (feedback) feedback.textContent = 'Muitas tentativas. Aguarde um minuto e tente novamente.';
                return;
            }

            if (!response.ok) {
                if (feedback) feedback.textContent = data.msg || 'Não foi possível cadastrar.';
                return;
            }

            evento.target.reset();
            alternarAbaAuth('login');
            document.getElementById('loginEmail').value = email;
            if (feedback) feedback.textContent = 'Conta criada! Agora faça login.';
        } catch (erro) {
            console.error('Erro no logon:', erro);
            if (feedback) feedback.textContent = 'Erro de conexão ao cadastrar.';
        }
    });

    // Logout
    document.getElementById('logoutBtn')?.addEventListener('click', async () => {
        const token = getToken();
        try {
            if (token) {
                const response = await fetch(`${API_URL}/autenticacao/logout`, {
                    method: 'POST',
                    headers: {
                        'Authorization': `Bearer ${token}`
                    }
                });
                if (response.status === 429) {
                    alert('Muitas requisições. Aguarde um instante para sair.');
                    return;
                }
            }
        } catch (erro) {
            console.error('Erro no logout:', erro);
        } finally {
            limparSessao();
        }
    });

    // Modal e formulário de cadastro de produto
    document.getElementById('openProdutoModalBtn')?.addEventListener('click', () => {
        const feedback = document.getElementById('produtoFeedback');
        if (feedback) feedback.textContent = '';
        abrirModal('produtoModal');
    });
    document.getElementById('closeProdutoModalBtn')?.addEventListener('click', () => {
        fecharModal('produtoModal');
    });

    document.getElementById('produtoForm')?.addEventListener('submit', async (evento) => {
        evento.preventDefault();
        const feedback = document.getElementById('produtoFeedback');
        const token = getToken();

        if (!token) {
            if (feedback) feedback.textContent = 'Você precisa estar logado para cadastrar produtos.';
            return;
        }

        const payload = {
            nome: document.getElementById('prodNome').value.trim(),
            preco: parseFloat(document.getElementById('prodPreco').value),
            avaliacao: parseInt(document.getElementById('prodAvaliacao').value, 10),
            categoria: document.getElementById('prodCategoria').value.trim()
        };

        try {
            const response = await fetch(`${API_URL}/produtos_novos`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify(payload)
            });

            const data = await response.json().catch(() => ({}));

            if (response.status === 429) {
                if (feedback) feedback.textContent = 'Limite de cadastros atingido. Aguarde um minuto.';
                return;
            }

            if (response.status === 401) {
                limparSessao();
                if (feedback) feedback.textContent = 'Sessão expirada ou inválida. Faça login novamente.';
                return;
            }

            if (!response.ok) {
                if (feedback) feedback.textContent = data.erro || data.error || 'Erro ao cadastrar produto.';
                return;
            }

            evento.target.reset();
            document.getElementById('prodAvaliacao').value = '5';
            fecharModal('produtoModal');
            await carregarProdutos();
        } catch (erro) {
            console.error('Erro ao cadastrar produto:', erro);
            if (feedback) feedback.textContent = 'Erro de conexão ao salvar produto.';
        }
    });
});

// Busca os produtos na API
async function carregarProdutos(busca = '') {
    try {
        const params = new URLSearchParams();
        if (busca) {
            params.set('busca', busca);
        }

        const url = params.toString() ? `/produtos?${params.toString()}` : '/produtos';
        const response = await fetch(url);

        if (response.status === 429) {
            const grid = document.getElementById('productGrid');
            if (grid) {
                grid.textContent = 'Muitas requisições. Aguarde um instante para pesquisar novamente.';
            }
            return;
        }

        if (!response.ok) {
            throw new Error('Erro ao buscar produtos');
        }

        const dados = await response.json();
        tdsprod = Array.isArray(dados) ? dados : [];

        // Adiciona a URL da foto a cada produto
        tdsprod.forEach(produto => {
            produto.imagem = IMAGENS_PRODUTOS[produto.id];
        });

        // Exibe os produtos com suas fotos
        renderizarProdutos(tdsprod);
    } catch (erro) {
        console.error('Erro ao carregar produtos:', erro);
    }
}

function montarHtmlCardProduto(templateHTML, produto) {
    const imagemComFoto = produto.imagem || IMAGENS_PRODUTOS[produto.id];
    const precoFormatado = Number(produto.preco).toLocaleString('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    });

    return templateHTML
        .replaceAll(
            '{{IMAGEM}}',
            imagemComFoto || (
                'https://placehold.co/300x200/ffb6d9/ffffff?text=' +
                encodeURIComponent(produto.nome)
            )
        )
        .replaceAll('{{NOME}}', produto.nome)
        .replaceAll('{{PRECO}}', precoFormatado);
}

// Cards dos produtos na página
async function renderizarProdutos(listaProdutos) {
    const grid = document.getElementById('productGrid');
    if (!grid) return;

    grid.innerHTML = '';

    try {
        const responseTemplate = await fetch('/static/cards.html');

        if (!responseTemplate.ok) {
            throw new Error('Não foi possível carregar os cards');
        }

        const templateHTML = await responseTemplate.text();

        listaProdutos.forEach(produto => {
            const cardHTML = montarHtmlCardProduto(templateHTML, produto);
            grid.insertAdjacentHTML('beforeend', cardHTML);
        });

        if (listaProdutos.length === 0) {
            grid.textContent = 'Nenhum produto encontrado.';
        }
    } catch (erro) {
        console.error('Erro ao carregar os cards:', erro);
        grid.textContent = 'Não foi possível exibir os produtos.';
    }
}

// Busca usuários na API e renderiza card_user seguido pelos cards dos produtos do usuário
async function buscarERenderizarUsuarios(usernameBusca) {
    const grid = document.getElementById('productGrid');
    if (!grid) return;

    grid.innerHTML = '';

    try {
        const [responseUsers, responseUserCard, responseProdCard] = await Promise.all([
            fetch('/users'),
            fetch('/static/card_user.html'),
            fetch('/static/cards.html')
        ]);

        if (responseUsers.status === 429) {
            const grid = document.getElementById('productGrid');
            if (grid) {
                grid.textContent = 'Muitas requisições. Aguarde um instante para pesquisar novamente.';
            }
            return;
        }
        
        if (!responseUsers.ok) {
            throw new Error('Erro ao buscar usuários');
        }

        if (!responseUserCard.ok || !responseProdCard.ok) {
            throw new Error('Não foi possível carregar os templates');
        }

        const listaUsers = await responseUsers.json();
        const userTemplateHTML = await responseUserCard.text();
        const prodTemplateHTML = await responseProdCard.text();

        // Filtra pelo nome do usuário caso o usuário tenha digitado algo após o '@'
        const usuariosFiltrados = Array.isArray(listaUsers)
            ? listaUsers.filter(user => {
                if (!usernameBusca) return true;
                const nomeLimpo = String(user.nome || '').replace(/^@+/, '').toLocaleLowerCase('pt-BR');
                return nomeLimpo.includes(usernameBusca);
            })
            : [];

        if (usuariosFiltrados.length === 0) {
            grid.textContent = 'Nenhum usuário encontrado.';
            return;
        }

        usuariosFiltrados.forEach(user => {
            const nomeFormatado = String(user.nome || '').startsWith('@')
                ? user.nome
                : `@${user.nome || ''}`;

            const userCardHTML = userTemplateHTML.replaceAll('{{NOME}}', nomeFormatado);
            grid.insertAdjacentHTML('beforeend', userCardHTML);

            const produtosDoUsuario = Array.isArray(user.produtos) ? user.produtos : [];
            produtosDoUsuario.forEach(produto => {
                const prodCardHTML = montarHtmlCardProduto(prodTemplateHTML, produto);
                grid.insertAdjacentHTML('beforeend', prodCardHTML);
            });
        });
    } catch (erro) {
        console.error('Erro ao buscar/exibir usuários:', erro);
        grid.textContent = 'Não foi possível exibir os usuários.';
    }
}

// 2 CARRINHO
function adicionarAoCarrinho(nomeProduto) {
    carrinho.push(nomeProduto);
    document.getElementById('cartCount').innerText = carrinho.length;
    alert(`"${nomeProduto}" foi adicionado ao seu carrinho! 🛒`);
}