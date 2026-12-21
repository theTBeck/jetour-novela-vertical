"""Gera 01 ESCALETA/ESCALETA_JETOUR_v1.1.html e .pdf a partir da versão 1.0, que não é alterada.
Mudam as cenas 01 a 04 do Episódio 01 (texto do Mestre, 21/12/2026) e o que depende delas."""
import re, subprocess, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent / "01 ESCALETA"
s = (raiz / "ESCALETA_JETOUR_v1.0.html").read_text(encoding="utf-8")

def t(velho, novo, n=1):
    global s
    assert s.count(velho) == n, (s.count(velho), velho)
    s = s.replace(velho, novo)

# Mestre, 21/12/2026: o encontro com o G700, pela Super Máquina e pelo Cavaleiro Solitário.
t("<p>No escuro, um carro buzina duas vezes e pisca os faróis para ele. É o G700 dele, à espera, como o cavalo de Odin espera o cavaleiro.</p>",
  "<p>No fundo do estacionamento, uma nuvem de fumaça e escombros. Lá dentro, um painel acende sozinho e pulsa, como uma respiração; o motor liga sozinho e ruge; os faróis acendem de uma vez e rasgam a fumaça, como o Batmóvel que acorda em <em>The Batman</em> (2022). É o G700 dele. Ele sai da nuvem de ré e vem buscá-lo, como o cavalo de Odin vai buscar o cavaleiro, e cumprimenta com duas buzinadas curtas. A inteligência artificial do carro fala com ele, calma e um pouco irônica: imagina que a reunião do conselho foi cancelada e recomenda que ele entre. Ele hesita; o carro encosta nele e insiste. Magaiver entra e mete o pé.</p>\n          <p class=\"nota\"><strong>Direção · </strong>A voz e o painel do K.I.T.T., de <em>A Super Máquina</em> (1982); o comportamento do Silver, o cavalo de <em>O Cavaleiro Solitário</em> (2013), que escolhe o herói e vai buscá-lo. Referências em PERSONAGENS/O CARRO.</p>")

# Mestre, 21/12/2026: o nome do carro na cartela é só Jetour G700.
t('<strong>Jetour G700</strong> · “Sleipnir” · ', '<strong>Jetour G700</strong> · ')

# Mestre, 21/12/2026: os saltos pela referência de Velozes e Furiosos 7.
t("<p>Três cabeças o perseguem de prédio em prédio — a Soberana, a Gélida e a Tempestade —, congelando marquises e explodindo antenas. Ele segue acelerando e saltando de prédio em prédio até chegar ao chão.</p>",
  "<p>Dentro de cada prédio, o G700 vaza o andar inteiro a toda, arrebentando divisórias de vidro, mesas e monitores, até a fachada do outro lado; e salta de novo, cada vez mais baixo, pelos prédios verdes em escada da maquete. No ar, câmera lenta: o motor some, ficam o vento e o vidro. No pouso, o baque seco da suspensão. Três cabeças o perseguem de prédio em prédio — a Soberana, a Gélida e a Tempestade —, congelando marquises e explodindo antenas. Ele atravessa cinco prédios, cada salto mais baixo, enquanto a Soberana derruba atrás dele todos os prédios por onde passou, no sol forte do nascer do dia e na chuva. Não cai: aterrissa na Faria Lima e vaza pela avenida.</p>\n          <p class=\"nota\"><strong>Direção · </strong>Plano a plano igual a <em>Velozes e Furiosos 7</em> (2015), as torres de Abu Dhabi: os mesmos takes, câmeras lentas, planos em alta velocidade e vidro estourando; só o fim muda. Decupagem da referência: pesquisa/velozes-7/decupagem-plano-a-plano.md.</p>")

# Mestre, 21/12/2026: o raio da Soberana é de energia pura, não de sombra.
t("raio de sombra que apaga a luz por onde passa, como o lobo que engole o Sol.",
  "raio de energia pura, como a luz do sol concentrada num só feixe, forte o bastante para atravessar a Terra inteira.")

CENAS = '''<section id="v1-ep01-cena-01">
          <h3>Cena 01 · A Faria Lima e o elevador</h3>
          <p class="slug">EXT. AVENIDA FARIA LIMA – AMANHECER · INT. ELEVADOR PANORÂMICO – AMANHECER</p>
          <p>Do alto, muito aberto: São Paulo amanhece. No horizonte, lá na serra, a cabeça do sol começa a nascer e a brilhar. Só em cima da Faria Lima há um teto de nuvens azuis, como se uma tempestade estivesse chegando ali e em mais nenhum lugar. O reflexo do sol nesse tapete cria detalhes de laranja.</p>
          <p>Cai uma chuva fina, daquelas insuportáveis. Há névoa, neblina de manhã cedo. Os raios do sol atravessam os buracos das nuvens e marcam a arquitetura.</p>
          <p class="narrador"><strong>Narrador (em off):</strong> “Os antigos diziam que o fim do mundo começa quando o lobo engole o Sol. Em São Paulo, começa dentro de um elevador.”</p>
          <p>A câmera voa cada vez mais perto do prédio da Atlas. Quando já está quase fechada nele, alguma coisa acontece por cima das nuvens: clarões, como explosões, ou as asas da Soberana batendo. A gente não percebe.</p>
          <p class="nota"><strong>Direção · </strong>Câmera em drone, num movimento só, do plano aberto até a torre. Nenhum drone, luz ou equipamento em quadro. Pela maquete, o voo vem do sudoeste: a torre fica alinhada com o sol nascendo. O 16:9 abre a cidade; o 9:16 ergue a torre.</p>
          <p>Corta. Já estamos dentro do elevador. MAGAIVER, o fundador e diretor-executivo (CEO) de uma multinacional de tecnologia, sobe olhando o horizonte, com a luz do sol entrando pelo vidro. Cada laje que passa cria uma sombra. Ele olha fixo para os botões, do 0 até o último andar. O elevador sobe e demora.</p>
          <p>No pulso, um relógio com a inteligência artificial da empresa dele avisa: a reunião do conselho está chegando.</p>
          <p>A crise começa devagar, pelas mãos. Elas tremem, e os punhos se fecham sozinhos. Depois, a respiração. Ele se abaixa, sem se ajoelhar, se contorce, cobre o rosto, se levanta e volta a olhar fixo. No meio do ataque, a voz do relógio repete que a reunião do conselho se aproxima.</p>
          <p>Ele não percebe que lá fora chega uma tempestade gigante, nem que os raios de sol que atravessam o elevador vêm cobertos de água e de chuva.</p>
          <p class="nota"><strong>Direção · </strong>A chuva é a textura: é nela que a luz se imprime no fotograma. Referência da chuva, para o episódio inteiro: <em>The Batman</em> (2022). Chove o tempo todo, e a chuva só aparece com a luz por trás. Lá é noite; aqui é um amanhecer escurecido pelo teto de nuvens, com postes e faróis ainda acesos e o laranja do sol no lugar do laranja dos postes. Referências da crise: primeiro <em>Ted Lasso</em>, as mãos tremendo e o som abafado, com zumbido e coração; depois <em>The Bear</em>, o corpo que se agacha e a voz calma que corta o barulho.</p>
          <p class="cartela">Congela. <strong>Magaiver</strong> · “O Fundador” · Construiu um império. Esqueceu de construir uma saída.</p>
          <p class="gancho"><strong>Gancho:</strong> as portas se abrem com um estrondo de metal. Lá fora, o estrondo continua: uma pata gigantesca atravessa as nuvens e pisa no começo da avenida.</p>
        </section>

        <section id="v1-ep01-cena-02">
          <h3>Cena 02 · O corredor e a avenida</h3>
          <p class="slug">INT. ANTESSALA E CORREDOR DA ATLAS – DIA · EXT. AVENIDA FARIA LIMA – DIA</p>
          <p>O barulho de todo o escritório cai em cima de Magaiver. Ele dá bom-dia à secretária, DEISE, sentada à mesa. Ela se levanta e vai atrás dele, com o tablet, os óculos pontuais e gestos apressados.</p>
          <p class="cartela">Congela. <strong>Deise</strong> · “O Metrônomo” · Nunca atrasou um segundo. Nunca deixou ninguém respirar.</p>
          <p>Deise fala, e os cortes vão dela para ele. A crise muda: o som e a imagem pulsam dentro dele. Cada telefone, cada tecla, cada passo dela é um impacto.</p>
          <p class="nota"><strong>Direção · </strong>Referência: <em>O Procurado</em> (2008), a crise no cubículo: a imagem pulsa com o coração, o grampeador soa alto demais, a boca de quem fala enche o quadro.</p>
          <p>De repente, corta para fora. A Soberana está chegando. Ela atravessa a Faria Lima inteira e destrói a Faria Lima inteira.</p>
          <p class="nota"><strong>Direção · </strong>Edição paralela: a batida que ele ouve por dentro vira os passos dela lá fora. Câmera na mão, no meio de quem corre na chuva.</p>
          <p>De volta ao corredor, de janelas enormes e madeira, apertado como uma jaula. Magaiver caminha com Deise falando atrás dele; só ela fala com ele. Mas a equipe dele, a menor parte do andar, que Deise comanda, faz barulho em volta, das salas de vidro, do café, dos lounges, e ele escuta tudo, cada som mais alto que o anterior. A sensibilidade aos sons vai crescendo, e ele vai surtando. As mãos esfriam, e ele deixa de senti-las. O passo acelera; as paredes parecem se fechar.</p>
          <p class="gancho"><strong>Gancho:</strong> Magaiver entra na própria sala e fecha a porta na cara de Deise.</p>
        </section>

        <section id="v1-ep01-cena-03">
          <h3>Cena 03 · A sala de vidro e o tablet</h3>
          <p class="slug">INT. SALA DA PRESIDÊNCIA – DIA</p>
          <p>A presidência ocupa a maior parte do andar, cerca de 70%, toda de vidro, com vista panorâmica da cidade; os outros 30% são a equipe dele, sob o comando de Deise. A presidência é um paraíso feito para um homem só: mesa gigante só dele, mesa de reuniões, um canto de descanso com poltrona, uma ilha de monitores atrás de divisórias, onde ele trabalha com a inteligência artificial dele, e um jardim interno. A porta fechada não traz silêncio. Magaiver desaba na poltrona, e o surto vem de verdade: ele sente todo o barulho de uma vez, e só piora.</p>
          <p>De repente, Deise abre a porta, como se o salvasse. O barulho para. Mas ela só quer lembrar que ele precisa fazer o Pix da mãe.</p>
          <p>Ele olha para ela e, quase sem voz, pede: “Deise, por favor, me deixa respirar. Me dá um tempo, por favor.” Em primeiro plano, ele tenta respirar, o corpo pulsando; tenta se retomar e falar com ela de novo, e o ar não vem. Atrás deles, em toda a volta do vidro, a Soberana destrói a cidade. Eles não percebem.</p>
          <p class="nota"><strong>Direção · </strong>O público vê antes deles. A conversa em primeiro plano; o desastre no fundo, cada vez mais perto. A chuva escorre em toda a volta do vidro e embaça a cidade.</p>
          <p class="gancho"><strong>Gancho:</strong> Um clarão laranja nos óculos de Deise: a Soberana rasga por cima do prédio grande e quadrado em frente à torre e o destrói, e dali começa a ver os dois lá dentro. Deise ergue os olhos, vê a Soberana e congela. O tablet cai no chão.</p>
        </section>

        <section id="v1-ep01-cena-04">
          <h3>Cena 04 · O olhar e a queda da torre</h3>
          <p class="slug">INT. SALA DA PRESIDÊNCIA – DIA · EXT. AVENIDA FARIA LIMA E TORRE ATLAS – DIA</p>
          <p>Magaiver segue o olhar de Deise e se vira. Primeiro, um reflexo no vidro; depois, uma sombra entre as torres; então, ela inteira: um dragão gigante de sete cabeças e corpo escuro, de olhos de fogo. As asas abertas, laranja e vinho, cobrem o céu.</p>
          <p>A cabeça central, a Soberana, a que pensa pelo corpo, abre a boca para o céu e dispara um raio de energia pura, como a luz do sol concentrada num só feixe, forte o bastante para atravessar a Terra inteira. Por um instante, tudo fica branco de luz.</p>
          <p class="cartela">Congela. <strong>Soberana</strong> · “O Ragnarök” · Não marcou reunião. Veio encerrar o trimestre.</p>
          <p>A Soberana olha para Magaiver, e os dois se conectam. Ele puxa o ar e prende a respiração; ela não respira, só foca nele. É nesse olhar que ela decide atacar. Corte seco: ela já está colada na torre, tão perto que basta esticar um pescoço. Uma cabeça se estica, alcança o prédio e começa a rasgá-lo; as outras surgem por trás dos prédios vizinhos, uma de cada vez, e atacam.</p>
          <p>Três cabeças atacam o prédio por baixo; a quarta e a quinta, o meio. A cabeça central vem na direção dele, enquanto as outras seis arregaçam o prédio inteiro; quem perfura o andar e invade a sala é a cabeça de trás, a do pescoço mais comprido. Magaiver arrasta Deise, ainda congelada, e a salva da mordida.</p>
          <p>Uma cabeça começa a derrubar o prédio. Os dois sentem que ele se inclina e começam a deslizar. Magaiver consegue segurar Deise, mas esbarra numa bancada do escritório, e ela se solta. O tablet desliza ao lado dela; Deise o agarra, tenta mexer no WhatsApp, cai para outro andar e some.</p>
          <p>Magaiver atravessa a janela, quebrando o vidro, e desliza pela fachada inclinada, entre executivos, assistentes, mesas e computadores que voam em volta.</p>
          <p class="nota"><strong>Direção · </strong>Câmera girando em volta da queda; destroços em câmera lenta, cortados por impacto seco. Referência: <em>Transformers 3</em> (2011), o arranha-céu do Shockwave e do verme gigante: o prédio tomba e se apoia no vizinho, o piso vira rampa, eles estouram o vidro em câmera lenta e deslizam pela fachada entre móveis; a câmera desliza junto, às vezes à frente olhando para trás, e gira; a mão que quase alcança é o coração da cena. Depois, no G700, <em>Velozes e Furiosos 7</em> (2015), os saltos entre as torres, pelos prédios verdes da maquete.</p>
          <p class="gancho"><strong>Gancho:</strong> uma das cabeças atravessa o prédio de um lado a outro e sai bem na frente de Magaiver, de boca aberta.</p>
        </section>

        '''
a, b = s.index('<section id="v1-ep01-cena-01">'), s.index('<section id="v1-ep01-cena-05">')
s = s[:a] + CENAS + s[b:]

t("Escaleta JETOUR G700 · versão 1.0", "Escaleta JETOUR G700 · versão 1.1", 2)
t("Versão 1.0 · em uso", "Versão 1.1 · proposta, à espera da aprovação do Mestre")
s, n = re.subn(r' Versão editável no <a href="https://docs\.google.*?</a> · <a href="01%20ESCALETA.*?</a>\.', "", s)
assert n == 1
t("Rascunho no Gemini 4 Neon;", "Versão 1.1, de 21 de dezembro: abertura, crise, sala e queda do Episódio 01 reescritas pelo texto da direção. Rascunho da 1.0 no Gemini 4 Neon;")
t("Azul soturno e vermelho-sangue no Episódio 01", "Azul de tempestade com reflexos laranja do sol no Episódio 01")
t("o céu de sangue do Ragnarök", "a tempestade do Ragnarök")
t("Inspirado na Tiamat da cultura pop moderna — só inspiração: o nosso dragão não tem esse nome nem esse desenho.", "O nosso dragão se chama Soberana, o mesmo nome da cabeça central, a que pensa pelo corpo. As outras seis cabeças têm nome próprio. O que cada cabeça solta será definido depois pela direção; os ataques abaixo vêm da versão 1.0. Inspirado na Tiamat da cultura pop moderna — só inspiração: o nosso dragão não tem esse nome nem esse desenho.")
t("<strong>Soberana</strong> — a do meio, a maior.", "<strong>Soberana</strong> — a do meio, a maior, a que pensa pelo corpo.")
t("a secretária está na mesa dela, com o iPad e os óculos", "Deise está na mesa dela, com o tablet e os óculos")
t("sem nuvem de sangue", "sem nuvem de tempestade")
t("O surto e a fuga", "Um herói em fuga", 2)
t("Notas da versão 1.0", "Notas da versão 1.1")
t("o iPad da secretária e a Nvidia, como medida do porte da empresa, vêm do texto da direção; a empresa de Magaiver não leva nome de empresa real.", "o aparelho de Deise é um tablet, sem marca; a empresa de Magaiver é a Atlas e não leva nome de empresa real.")
t("<li>Entraram nesta versão:", "<li>Entraram na versão 1.1: a abertura aérea na Faria Lima ao amanhecer, o relógio com inteligência artificial, a crise em três etapas, a Soberana em edição paralela, o tablet que cai e o sumiço de Deise na queda. Saíram a sacada, a Avenida Paulista e o salto de Magaiver com a secretária.</li>\n          <li>Entraram na versão 1.0:")
dst, pdf = raiz / "ESCALETA_JETOUR_v1.1.html", raiz / "ESCALETA_JETOUR_v1.1.pdf"
dst.write_text(s, encoding="utf-8")
subprocess.run([r"C:\Program Files\Google\Chrome\Application\chrome.exe", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf}", dst.as_uri()], check=True, capture_output=True, timeout=90)
print(dst.name, pdf.stat().st_size)
