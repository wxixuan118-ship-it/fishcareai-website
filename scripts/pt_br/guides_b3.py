"""pt-BR guides, batch 2 (2026-12-12): angelfish, swordtail, molly, discus.
{placeholders} are resolved to /pt-br/ paths by guides_more.py."""
from guides_b1 import tb
from guides_b2 import MERCK

BANDEIRA = {
 "path": "/guides/angelfish-care/",
 "keyword": "acará bandeira aquário",
 "crumb": "Acará-bandeira: cuidados",
 "card": "Litros, altura do aquário, água, companheiros e formação de casais.",
 "group": "bandeira", "tag": "🐠 Acará-bandeira", "image": "/assets/encyclopedia/real/angelfish-wikimedia-real.jpg",
 "title": "Acará-bandeira: aquário ideal, litros, água e companheiros",
 "description": "Como criar acará-bandeira: aquário alto a partir de 110 litros, 24 a 29 °C, pH, tipos, companheiros, reprodução e erros comuns de iniciantes.",
 "h1": "Acará-bandeira: aquário, água, companheiros e reprodução",
 "meta": ["📏 110 litros para um par", "↕️ 45 cm de altura ou mais", "🌡️ 24 a 29 °C"],
 "toc": [("ficha","Ficha rápida"),("litros","Tamanho do aquário"),("agua","Água e temperatura"),("montagem","Montagem"),("comida","Alimentação"),("companhia","Companheiros"),("tipos","Tipos"),("crescimento","Tamanho e crescimento"),("reproducao","Reprodução"),("saude","Saúde"),("faq","Perguntas frequentes")],
 "body": """
<p>O <strong>acará-bandeira</strong> (<em>Pterophyllum scalare</em>) precisa de um aquário <strong>alto</strong>, já ciclado, com pelo menos <strong>110 litros</strong> para um par adulto e 200 litros ou mais para um grupo. Mantenha a água entre 24 e 29 °C e escolha companheiros grandes demais para caber na boca dele. É um ciclídeo amazônico: parece calmo, mas defende território quando forma casal.</p>
<h2 id="ficha">Ficha rápida do acará-bandeira</h2>
""" + tb(["Item","Referência"],
 ["Aquário","110 litros para um par; 200 ou mais para grupo"],
 ["Altura do aquário","45 cm no mínimo; 60 cm é melhor"],
 ["Temperatura","24 a 29 °C"],
 ["pH","6,5 a 7,5"],
 ["Dureza","3 a 8 dGH"],
 ["Amônia e nitrito","Zero"],
 ["Nitrato","Abaixo de 20 ppm"],
 ["Tamanho adulto","Cerca de 15 cm de corpo; 25 a 30 cm de ponta a ponta das nadadeiras"],
 ["Tempo de vida","Cerca de 10 a 12 anos"]) + """
<h2 id="litros">Acará-bandeira em aquário de 50, 100 ou 200 litros?</h2>
""" + tb(["Aquário","Serve para quê?"],
 ["50 litros","Não serve nem para um par adulto"],
 ["100 litros","No limite para um par, e só se for alto. Prefira um maior"],
 ["150 litros","Par com mais folga"],
 ["200 litros ou mais","Grupo de 4 a 6, com plantas dividindo o espaço"]) + """
<p>O Seriously Fish é mais exigente e sugere cerca de 100 × 40 × 50 cm, algo como 200 litros, já para começar. A altura importa tanto quanto o volume, porque as nadadeiras de um adulto podem somar 30 cm na vertical. Um aquário largo e raso não resolve. Use a <a href="{calc}">calculadora de litros</a> para saber quanto o seu tem de verdade.</p>
<p>Filhotes do tamanho de uma moeda enganam: eles crescem de 0,6 a 1,3 cm por mês e ficam adultos entre 12 e 18 meses. Montar logo o aquário definitivo sai mais barato.</p>
<h2 id="agua">Água e temperatura</h2>
<p>Abaixo de 23 °C, o metabolismo desacelera e as doenças aparecem. Use aquecedor com termostato e confira com um termômetro separado. A maioria dos peixes nascidos em cativeiro aceita bem pH 7,0: água estável vale mais do que água “perfeita”.</p>
<p>Troque 25% por semana, com água sem cloro. As nadadeiras longas são as primeiras a mostrar que a água piorou, com bordas gastas. Se o aquário é novo, complete antes a <a href="{ciclo}">ciclagem</a>.</p>
<h2 id="montagem">Como montar o aquário</h2>
<ul><li><strong>Plantas altas e troncos na vertical</strong>, como a espada-amazônica. Eles imitam o ambiente natural e quebram a linha de visão entre os peixes.</li><li><strong>Centro livre</strong> para nadar.</li><li><strong>Filtro de fluxo suave.</strong> Correnteza forte cansa e danifica as nadadeiras.</li><li><strong>Algumas plantas flutuantes</strong>, que reduzem a luz direta.</li></ul>
<h2 id="comida">Alimentação</h2>
<p>Ração para ciclídeos ou em flocos, de boa qualidade, duas vezes por dia, o suficiente para 3 ou 4 minutos. Complete com artêmia, dáfnia e larvas de mosquito congeladas. Filhotes comem mais vezes. O plano completo está em <a href="{bandfood}">o que o acará-bandeira come</a>.</p>
<h2 id="companhia">Peixes compatíveis com acará-bandeira</h2>
""" + tb(["Boa escolha","Melhor evitar"],
 ["Tetra-preto e outros tetras de corpo alto","Neon, cardinal e tetra ember: viram comida"],
 ["Coridoras","Barbo-sumatra e tetra serpae: mordem nadadeiras"],
 ["Cascudo ancistrus","Ciclídeos agressivos"],
 ["Ramirezi","Camarões pequenos"],
 ["Peixes arco-íris pacíficos","Acará-disco: possível, mas exige água mais quente e vigilância"]) + """
<div class="callout callout-warn"><strong>Neon com acará-bandeira?</strong> A combinação é popular, mas arriscada. Enquanto o acará é pequeno, dá certo. Com 10 a 12 cm, ele passa a ver o neon como refeição.</div>
<h2 id="tipos">Tipos de acará-bandeira</h2>
""" + tb(["Tipo","Aparência"],
 ["Prateado (selvagem)","Prata com faixas pretas verticais; o mais próximo do original"],
 ["Marmorato","Manchas pretas irregulares sobre fundo claro"],
 ["Negro","Corpo todo preto; pede água bem cuidada"],
 ["Dourado","Amarelo a laranja, quase sem preto"],
 ["Koi","Laranja, preto e branco"],
 ["Platinum","Branco perolado, olhos escuros"],
 ["Albino","Branco, olhos vermelhos; prefere luz fraca"],
 ["Véu","Qualquer cor com nadadeiras longas; mais lento e vulnerável"]) + """
<p>O cuidado básico é o mesmo em todos. O <strong>acará-bandeira altum</strong> (<em>P. altum</em>) é outra espécie, maior e mais exigente.</p>
<h2 id="crescimento">Quanto cresce o acará-bandeira?</h2>
<p>O corpo chega a cerca de 15 cm. Das pontas das nadadeiras de cima às de baixo, são 25 a 30 cm. Peixe que passou a juventude em aquário apertado ou água ruim raramente recupera o tamanho depois.</p>
<h2 id="reproducao">Reprodução: macho, fêmea e casal</h2>
<p>Separar macho e fêmea pela aparência é pouco confiável. Alguns machos adultos formam uma pequena saliência na testa, mas muitos não. O caminho prático é criar <strong>5 ou 6 jovens juntos</strong> e esperar o casal se formar.</p>
<ol><li>O par escolhe e limpa uma folha larga ou outra superfície lisa.</li><li>A fêmea põe de 100 a 1.000 ovos em fileiras, e o macho fecunda.</li><li>Os ovos eclodem em 24 a 72 horas. As larvas ficam presas por mais 5 ou 6 dias, consumindo o saco vitelino.</li><li>Com cerca de uma semana, nadam livremente e comem náuplios de artêmia, 4 ou 5 vezes por dia.</li></ol>
<p>No aquário comunitário, quase todos os filhotes são comidos. É também a fase em que um grupo tranquilo há meses começa a brigar: não é doença, é defesa do ninho.</p>
<h2 id="saude">Problemas de saúde mais comuns</h2>
<ul><li><strong>Nadadeira gasta:</strong> água ruim ou mordida.</li><li><strong>Pontos brancos:</strong> siga o <a href="{ictio}">tratamento do íctio</a>.</li><li><strong>Furos na cabeça:</strong> ligados a água ruim e dieta pobre.</li><li><strong>Magreza com fezes em fio:</strong> possível parasita interno; procure um veterinário.</li></ul>
<p>Na compra, escolha peixes com barriga cheia, olhos limpos, nadadeiras erguidas e nado reto. Evite os que acabaram de chegar à loja.</p>
""",
 "faq": [
  ("Quantos litros precisa um acará-bandeira?", "110 litros para um par adulto, em aquário com 45 cm de altura ou mais. Para um grupo, 200 litros ou mais."),
  ("Acará-bandeira pode viver em aquário de 50 litros?", "Não como adulto. O corpo com as nadadeiras chega a 30 cm de altura, e o espaço fica insuficiente."),
  ("Acará-bandeira pode viver com neon?", "É arriscado. O adulto consegue engolir o neon. Prefira tetras maiores e de corpo alto."),
  ("Acará-bandeira pode ficar sozinho?", "Pode, mas é um peixe social. Funciona bem em um grupo de 5 ou 6 em aquário grande, ou como casal formado."),
  ("Quanto tempo vive um acará-bandeira?", "Cerca de 10 a 12 anos com bons cuidados. Em condições ruins, costuma viver de 5 a 7.")],
 "method": "Este guia resume nossa página em inglês e compara o volume mínimo com a ficha do Seriously Fish, que recomenda mais espaço. Os nomes das variedades seguem o uso comercial no Brasil e podem mudar de loja para loja.",
 "refs": [("Seriously Fish: Pterophyllum scalare (em inglês)","https://www.seriouslyfish.com/species/pterophyllum-scalare/")],
}

BAND_COMIDA = {
 "path": "/guides/what-do-angelfish-eat/",
 "keyword": "acará bandeira alimentação",
 "crumb": "Acará-bandeira: alimentação",
 "card": "Ração, alimentos congelados, rotina semanal e comida para alevinos.",
 "group": "bandeira", "tag": "🐠 Acará-bandeira", "image": "/assets/encyclopedia/real/angelfish-wikimedia-real.jpg",
 "title": "O que o acará-bandeira come: ração, vivos e rotina diária",
 "description": "O que o acará-bandeira come, quantas vezes por dia alimentar adultos e filhotes, melhores rações, alimentos congelados e erros que você deve evitar.",
 "h1": "O que o acará-bandeira come e quantas vezes por dia",
 "meta": ["🍽️ Adulto: 2 vezes por dia", "🐣 Filhote: 3 a 5 vezes", "⏱️ 3 a 4 minutos por refeição"],
 "toc": [("plano","Plano de alimentação"),("racao","Melhor ração"),("semana","Exemplo de semana"),("vegetais","Parte vegetal"),("alevinos","Alevinos"),("condicao","O peixe está bem nutrido?"),("recusa","Não quer comer"),("erros","Erros comuns"),("faq","Perguntas frequentes")],
 "body": """
<p>O <strong>acará-bandeira come</strong> ração para ciclídeos ou em flocos como base e alimentos congelados, como artêmia, dáfnia e larvas de mosquito, para variar. Adultos comem <strong>duas vezes por dia</strong>; filhotes, de três a cinco. Cada refeição deve acabar em 3 ou 4 minutos.</p>
<h2 id="plano">Plano de alimentação por idade</h2>
""" + tb(["Fase","Refeições por dia","O que oferecer"],
 ["Alevino nadando livre","4 a 5","Náuplios de artêmia recém-eclodidos"],
 ["Filhote em crescimento","3 a 5","Ração fina, artêmia e dáfnia"],
 ["Adulto","2","Ração de base e congelados algumas vezes por semana"],
 ["Casal antes da desova","2, mais ricas por alguns dias","Congelados ou vivos; depois volte ao normal"]) + """
<h2 id="racao">Como escolher a ração</h2>
<p>Procure peixe ou camarão identificado entre os primeiros ingredientes. Grãos que afundam devagar combinam com ele, que come na superfície e no meio da água. Evite ração que solta muito pó, porque ela turva a água sem alimentar ninguém. Ajuste o tamanho ao menor peixe do grupo.</p>
<h2 id="semana">Exemplo de semana para um adulto</h2>
""" + tb(["Dia","Manhã","Noite"],
 ["Segunda","Ração","Ração"],
 ["Terça","Ração","Artêmia congelada"],
 ["Quarta","Ração","Flocos com espirulina"],
 ["Quinta","Ração","Dáfnia congelada"],
 ["Sexta","Ração","Ração"],
 ["Sábado","Ração","Larva de mosquito congelada"],
 ["Domingo","Ração","Porção pequena ou nada"]) + """
<p>É só um modelo. O que importa é ter uma boa base, variar duas ou três vezes por semana e não exagerar. Descongele tudo antes de servir.</p>
<h2 id="vegetais">Ele precisa de vegetais?</h2>
<p>Em pequena parte. Na natureza, o acará-bandeira caça insetos, vermes e crustáceos entre raízes e plantas e acaba ingerindo algas e matéria vegetal. No aquário, flocos com espirulina, espinafre escaldado ou ervilha sem casca, de vez em quando, dão fibra e ajudam o intestino. Ele não é vegetariano, então não troque a base por isso.</p>
<h2 id="alevinos">O que dar aos alevinos</h2>
<p>Nos primeiros dias, as larvas ficam presas à folha e vivem do saco vitelino: não precisam de comida. Quando passam a nadar livremente, com cerca de uma semana, ofereça náuplios de artêmia em porções minúsculas e frequentes. Sifone os restos com cuidado. Como crescem em ritmos diferentes, veja se os menores estão conseguindo comer. A desova está explicada no guia do <a href="{band}">acará-bandeira</a>.</p>
<h2 id="condicao">Como saber se ele está bem alimentado</h2>
""" + tb(["Sinal","O que indica"],
 ["Barriga levemente arredondada, cor viva, nadadeiras inteiras","Dieta adequada"],
 ["Barriga funda","Falta comida, ou outro peixe come antes"],
 ["Barriga muito inchada","Excesso ou prisão de ventre; faça um dia de jejum e observe"],
 ["Fezes longas penduradas","Excesso, na maioria das vezes; se forem brancas e ele emagrecer, suspeite de parasita"],
 ["Filhote que não cresce","Pouca comida, água ruim ou disputa"]) + """
<h2 id="recusa">Acará-bandeira não quer comer</h2>
<p>Teste amônia e nitrito e confira se a água está acima de 24 °C. Peixe recém-chegado pode levar alguns dias para aceitar comida nova: artêmia congelada costuma abrir o apetite. Um casal cuidando de ovos também come menos. Se a recusa vier com respiração rápida, isolamento ou <a href="{ictio}">pontos brancos</a>, trate como doença.</p>
<h2 id="erros">Erros comuns</h2>
<ul><li><strong>Comida demais.</strong> É pior do que pular uma refeição. O primeiro sinal pode ser a <a href="{turva}">água turva</a>.</li><li><strong>Um alimento só, todo dia.</strong></li><li><strong>Peixinho vivo como comida.</strong> Pode trazer doenças.</li><li><strong>Pão e comida de gente.</strong></li><li><strong>Jogar tudo em um ponto só.</strong> Os tímidos ficam sem. Espalhe ou ofereça em dois lados.</li></ul>
""",
 "faq": [
  ("Quantas vezes por dia alimentar o acará-bandeira?", "Adultos, duas vezes. Filhotes, de três a cinco. Ofereça o que for comido em 3 ou 4 minutos."),
  ("Qual a melhor ração para acará-bandeira?", "Uma ração para ciclídeos ou em flocos com peixe ou camarão entre os primeiros ingredientes, em grão que caiba na boca e afunde devagar."),
  ("Acará-bandeira come outros peixes?", "Come os que couberem na boca, como neons e alevinos. Por isso não deve viver com espécies muito pequenas."),
  ("Acará-bandeira come plantas?", "Em geral, não destrói plantas. Pode beliscar algas e folhas, mas se alimenta principalmente de proteína."),
  ("Quantos dias o acará-bandeira fica sem comer?", "Um adulto saudável costuma passar bem alguns dias sem comida. Para ausências maiores, peça a alguém que ofereça porções já separadas.")],
 "method": "O plano vem do nosso guia em inglês sobre alimentação da espécie. A semana de exemplo é uma sugestão nossa, montada a partir dessas orientações: ajuste pelo corpo do peixe e pelos testes da água.",
 "refs": [],
}

ESPADA = {
 "path": "/guides/swordtail-fish-care-and-breeding/",
 "keyword": "peixe espada aquário",
 "crumb": "Peixe-espada de aquário",
 "card": "Macho e fêmea, litros, água, gestação e como salvar os filhotes.",
 "group": "viviparos", "tag": "🗡️ Vivíparos", "image": "/assets/encyclopedia/real/swordtail-wikimedia-real.jpg",
 "title": "Peixe-espada de aquário: macho e fêmea, cuidados e cria",
 "description": "Peixe-espada de água doce: diferença entre macho e fêmea, aquário de 75 litros, água, alimentação, gestação de 28 a 42 dias e cria dos filhotes.",
 "h1": "Peixe-espada de aquário: cuidados, macho e fêmea e reprodução",
 "meta": ["📏 A partir de 75 litros", "♀️ 3 fêmeas por macho", "🤰 Gestação de 28 a 42 dias"],
 "toc": [("qual","De qual peixe falamos"),("ficha","Ficha rápida"),("sexo","Macho e fêmea"),("aquario","Aquário"),("agua","Água"),("comida","Alimentação"),("reproducao","Gestação e parto"),("filhotes","Filhotes"),("companhia","Companheiros"),("tipos","Cores e tipos"),("faq","Perguntas frequentes")],
 "body": """
<p>O <strong>peixe-espada de aquário</strong> (<em>Xiphophorus hellerii</em>) é um vivíparo colorido, resistente e bom para iniciantes. Ele precisa de <strong>75 litros ou mais</strong>, água entre 22 e 26 °C, levemente alcalina, <strong>três fêmeas para cada macho</strong> e uma tampa bem fechada, porque salta muito.</p>
<h2 id="qual">Peixe-espada de água doce ou do mar?</h2>
<p>O nome confunde. Aqui falamos do peixinho ornamental de água doce, originário do México e da América Central. O espadarte, de bico longo, e o peixe-espada prateado vendido em peixarias são marinhos e não têm parentesco próximo com ele.</p>
<h2 id="ficha">Ficha rápida</h2>
""" + tb(["Item","Referência"],
 ["Aquário","75 litros para 3 ou 4; 110 ou mais para comunitário"],
 ["Temperatura","Ideal de 22 a 26 °C; tolera de 18 a 28 °C"],
 ["pH","7,0 a 8,3"],
 ["Dureza","12 a 30 dGH"],
 ["Nitrato","Abaixo de 25 ppm"],
 ["Tamanho máximo","14 cm nos machos e 16 cm nas fêmeas, segundo o FishBase; no aquário, em geral são menores"],
 ["Tempo de vida","3 a 5 anos"]) + """
<h2 id="sexo">Peixe-espada macho e fêmea: como diferenciar</h2>
""" + tb(["Detalhe","Macho","Fêmea"],
 ["Cauda","Parte de baixo prolongada em “espada”","Em leque, sem prolongamento"],
 ["Nadadeira anal","Fina, em forma de bastão (gonopódio)","Larga e triangular"],
 ["Corpo","Mais fino","Barriga mais cheia"],
 ["Mancha escura perto do ânus","Não tem","Tem, e escurece na gestação"],
 ["Comportamento","Persegue fêmeas e disputa com machos","Mais calma"]) + """
<p>O sinal mais confiável é a <strong>nadadeira anal</strong>, porque alguns machos desenvolvem a espada tarde. A diferença aparece por volta de 3 a 4 meses. Antes disso, todos parecem fêmeas.</p>
<h2 id="aquario">Aquário e tampa</h2>
<p>Prefira um modelo comprido, já que ele nada na horizontal. Plante as laterais e o fundo com rabo-de-raposa, samambaia-de-java ou valisnéria e deixe a frente livre. As plantas escondem as fêmeas e quebram a visão entre machos rivais. Confira seu volume na <a href="{calc}">calculadora de litros</a>.</p>
<div class="callout callout-warn"><strong>Feche as frestas.</strong> Vãos maiores que 5 mm, inclusive em volta de mangueiras e fios, bastam para uma fuga.</div>
<h2 id="agua">Água</h2>
<p>Ao contrário dos peixes amazônicos, o espada gosta de água <strong>dura e alcalina</strong>. Se a água da sua torneira é muito mole e ácida, meça GH e KH antes de comprar. Troque 25% por semana e mantenha amônia e nitrito em zero. O aquário deve estar <a href="{ciclo}">ciclado</a>.</p>
<h2 id="comida">Alimentação</h2>
<p>Ração em flocos ou micro grânulos, duas vezes por dia, em porções que acabem em 3 a 5 minutos. Duas ou três vezes por semana, ofereça abobrinha ou espinafre escaldado e também artêmia ou dáfnia. A variedade reforça o vermelho.</p>
<h2 id="reproducao">Peixe-espada grávida: sinais e tempo de gestação</h2>
<p>A gestação dura <strong>de 28 a 42 dias</strong>, conforme a temperatura. A barriga arredonda e a mancha perto da nadadeira anal escurece. A fêmea guarda esperma: depois de um único acasalamento, pode ter várias ninhadas, mesmo sem macho. Por isso, uma fêmea nova pode parir semanas depois da compra.</p>
<p>Com poucas fêmeas, o macho persegue sempre a mesma até ela parar de comer. Três por macho é o mínimo; quatro é melhor.</p>
<h2 id="filhotes">Como salvar os filhotes</h2>
<ol><li>Use musgo-de-java e plantas flutuantes em massa: os adultos comem os filhotes, inclusive a mãe.</li><li>Se quiser controlar, leve a fêmea para um aquário separado alguns dias antes e devolva logo após o parto.</li><li>Dê ração em pó de 4 a 5 vezes por dia.</li><li>Junte aos adultos com 6 a 8 semanas, quando já não cabem na boca deles.</li></ol>
<p>Planeje o destino dos filhotes. A espécie se reproduz sem ajuda e já se tornou invasora em águas quentes de vários países. Nunca a solte na natureza.</p>
<h2 id="companhia">Peixes compatíveis</h2>
<p>Platis, molinésias, guppies, tetras pacíficos, coridoras e colisas-anãs combinam. Evite barbo-sumatra, que morde a espada do macho, ciclídeos agressivos e peixes minúsculos. Veja também a <a href="{molly}">molinésia</a>, que aceita quase a mesma água.</p>
<h2 id="tipos">Cores e tipos de peixe-espada</h2>
""" + tb(["Tipo","Aparência"],
 ["Vermelho","O mais comum, com espada vermelha ou de borda amarela"],
 ["Verde","Próximo do selvagem, com faixa vermelha"],
 ["Preto","Escuro, às vezes esverdeado"],
 ["Pineapple","Amarelo-alaranjado, espada de borda escura"],
 ["Lira (lyretail)","As duas pontas da cauda alongadas; pede mais espaço"]) + """
<p>A fêmea pode virar macho? Fêmeas aparentes às vezes desenvolvem espada e traços masculinos, principalmente em grupos sem macho. É raro, não é doença, e as fontes divergem sobre a fertilidade desses peixes. O contrário não acontece.</p>
""",
 "faq": [
  ("Como saber se o peixe-espada é macho ou fêmea?", "Olhe a nadadeira anal: no macho é fina, como um bastão; na fêmea é larga e triangular. A espada na cauda também indica macho, mas pode aparecer tarde."),
  ("Quanto tempo dura a gestação do peixe-espada?", "De 28 a 42 dias. Água mais quente tende a encurtar o prazo."),
  ("Quantos litros precisa um peixe-espada?", "75 litros para um grupo de 3 ou 4 e 110 litros ou mais para um aquário comunitário."),
  ("Peixe-espada pode viver com betta?", "Não é uma boa dupla. O espada é ativo e colorido, prefere água mais dura e pode estressar ou provocar o betta."),
  ("Peixe-espada é bom para iniciantes?", "Sim. É resistente e come bem. O desafio é controlar a quantidade de filhotes e manter a tampa fechada.")],
 "method": "Os tamanhos máximos vêm do FishBase, e as demais faixas, do nosso guia em inglês. Sobre a mudança de sexo, as fontes discordam quanto à fertilidade, e por isso não afirmamos um resultado único.",
 "refs": [("FishBase: Xiphophorus hellerii (em inglês)","https://www.fishbase.se/summary/3231"),("Seriously Fish: Xiphophorus hellerii (em inglês)","https://www.seriouslyfish.com/species/xiphophorus-hellerii/")],
}

MOLLY = {
 "path": "/guides/molly-fish-care/",
 "keyword": "molinésia",
 "crumb": "Molinésia (peixe molly)",
 "card": "Tipos, água, gravidez, filhotes e por que ela treme ou morre cedo.",
 "group": "viviparos", "tag": "🖤 Vivíparos", "image": "/assets/molly/golden-molly-closeup.jpg",
 "title": "Molinésia (peixe molly): cuidados, tipos e reprodução",
 "description": "Como cuidar da molinésia, o peixe molly: aquário de 75 litros, água dura, 22 a 28 °C, tipos, molly grávida, filhotes e por que ela morre cedo.",
 "h1": "Molinésia (peixe molly): cuidados, tipos e reprodução",
 "meta": ["📏 A partir de 75 litros", "💧 Água dura, pH 7,5 a 8,2", "⏳ 3 a 5 anos"],
 "toc": [("ficha","Ficha rápida"),("agua","Água: o ponto mais importante"),("aquario","Aquário e grupo"),("comida","Alimentação"),("tipos","Tipos de molinésia"),("sexo","Macho e fêmea"),("gravida","Molly grávida"),("filhotes","Filhotes"),("companhia","Companheiros"),("treme","Por que treme"),("morre","Por que morre"),("faq","Perguntas frequentes")],
 "body": """
<p>A <strong>molinésia</strong>, também vendida como <strong>peixe molly</strong>, é um vivíparo do gênero <em>Poecilia</em>. Precisa de <strong>75 litros ou mais</strong> para um pequeno grupo, temperatura de 22 a 28 °C e, principalmente, <strong>água dura e alcalina</strong>. Tem fama de resistente, mas sofre em aquário novo e em água mole e ácida.</p>
<h2 id="ficha">Ficha rápida da molinésia</h2>
""" + tb(["Item","Referência"],
 ["Tamanho adulto","7 a 13 cm; a velífera pode chegar a 15 cm"],
 ["Tempo de vida","3 a 5 anos"],
 ["Aquário","75 litros para grupo pequeno; 110 ou mais para velíferas"],
 ["Grupo","5 ou mais, com 2 ou 3 fêmeas por macho"],
 ["Temperatura","22 a 28 °C, estável"],
 ["pH","7,5 a 8,2"],
 ["Alimentação","Onívora, com boa parte vegetal"]) + """
<h2 id="agua">Água: o que mais derruba a molinésia</h2>
<p>Em muitas cidades brasileiras, a torneira fornece água mole. Antes de comprar, meça <strong>pH, GH e KH</strong>. Se a água for naturalmente mole e ácida, outra espécie pode dar menos trabalho do que corrigir a química toda semana.</p>
<p><strong>Precisa de sal?</strong> Não como rotina. Algumas populações vivem em água salobra, mas as de loja vivem bem em água doce com minerais suficientes. O sal não fornece o cálcio e o magnésio medidos pelo GH, então não corrige água mole, e prejudica plantas, coridoras e outros companheiros.</p>
<p>Amônia e nitrito devem ficar em zero. Nunca use a molinésia para “ciclar” o aquário: faça a <a href="{ciclo}">ciclagem sem peixes</a>.</p>
<h2 id="aquario">Aquário e tamanho do grupo</h2>
<p>Escolha um modelo comprido, com plantas nas laterais e espaço livre no meio. Cinco é um bom grupo, desde que caiba: não aperte cinco peixes em 40 litros só para completar o número. Calcule o volume útil na <a href="{calc}">calculadora de litros</a> e lembre que a população aumenta sozinha.</p>
<h2 id="comida">O que a molinésia come</h2>
<ul><li><strong>Base, 60 a 70%:</strong> ração com alga ou espirulina.</li><li><strong>Vegetais:</strong> abobrinha e espinafre escaldados.</li><li><strong>Congelados, 2 ou 3 vezes por semana:</strong> dáfnia e artêmia.</li></ul>
<p>De 1 a 3 porções pequenas por dia, o que ela come em 1 ou 2 minutos. Ela belisca algas o dia todo, mas não resolve sozinha um aquário com excesso delas.</p>
<h2 id="tipos">Tipos de molinésia</h2>
""" + tb(["Tipo","Características"],
 ["Preta (black molly)","Toda preta; a mais comum e boa para começar"],
 ["Dálmata","Branca com pintas pretas"],
 ["Gold black / gold dust","Dourada com preto"],
 ["Laranja ou creamsicle","Laranja, às vezes com branco"],
 ["Marmorizada (tigre)","Manchas irregulares, cada uma diferente"],
 ["Branca","Branca ou creme"],
 ["Cauda de lira","Pontas da cauda alongadas; atrai mordidas"],
 ["Velífera (sailfin)","Dorsal enorme no macho; pede 110 litros ou mais"],
 ["Balão","Corpo encurtado por seleção; mais problemas de flutuação, não indicada para iniciantes"]) + """
<h2 id="sexo">Molinésia macho e fêmea</h2>
<p>O macho tem a nadadeira anal fina e pontuda, o gonopódio. A da fêmea é larga, em leque. A fêmea costuma ser maior e mais cheia. Mantenha 2 ou 3 fêmeas por macho para dividir a perseguição.</p>
<h2 id="gravida">Peixe molly grávida: sinais e tempo</h2>
<p>A gestação leva <strong>de 30 a 60 dias</strong>, mais curta em água mais quente. A barriga cresce e, perto do parto, parece quadrada. Em peixes claros, vê-se uma mancha escura perto da nadadeira anal; na molly preta ela não aparece, então guie-se pela forma do corpo.</p>
""" + tb(["Parece gravidez","Parece doença"],
 ["Barriga cresce aos poucos","Inchaço repentino"],
 ["Escamas lisas","Escamas eriçadas como pinha"],
 ["Nada e come normalmente","Apática, sem equilíbrio ou sem comer"]) + """
<p>A fêmea guarda esperma e pode ter várias ninhadas sem macho por perto. Um macho com barriga inchada, claro, nunca está grávido.</p>
<h2 id="filhotes">Filhotes de molinésia</h2>
<p>Nascem de 10 a mais de 100, já nadando. Os adultos os comem, então ofereça plantas flutuantes densas ou um aquário separado e ciclado, com filtro de espuma. Alimente de 3 a 4 vezes por dia com ração em pó e náuplios de artêmia. Eles levam de 4 a 9 meses para se tornarem adultos. Planeje para quem vai doá-los antes que o aquário lote.</p>
<h2 id="companhia">Peixes compatíveis com molinésia</h2>
<p>Platis, <a href="{espada}">peixe-espada</a>, guppies, peixes arco-íris e cascudo ancistrus aceitam água parecida. Entre coridoras e tetras, confirme a tolerância da espécie à água dura. Evite barbo-sumatra, ciclídeos agressivos, kinguio e camarões pequenos. Com betta, a diferença de água e o agito pesam contra: veja os <a href="{betta}">compatíveis com betta</a>.</p>
<h2 id="treme">Por que a molinésia treme no mesmo lugar</h2>
<p>Esse balanço sem sair do lugar, o <em>shimmy</em>, é um sintoma e não uma doença. As causas mais comuns são falta de minerais, variação de temperatura, amônia ou nitrito e estresse de transporte. Teste a água na hora, aumente a aeração se a respiração estiver rápida e corrija aos poucos. Jogar sal sem medir a dureza pode esconder a causa.</p>
<h2 id="morre">Por que minhas molinésias morrem</h2>
<ul><li>Aquário sem ciclagem.</li><li>Água mole ou instável.</li><li>Adaptação apressada na chegada.</li><li>Excesso de peixes e machos demais.</li><li>Doença trazida por peixe novo: faça quarentena de 2 a 4 semanas e aprenda a reconhecer o <a href="{ictio}">íctio</a>.</li></ul>
<p>Depois de uma morte, retire o corpo, teste a água, anote o que mudou nos últimos dias e espere antes de comprar outra.</p>
""",
 "faq": [
  ("Quanto tempo vive um peixe molly?", "De 3 a 5 anos, com água adequada e pouco estresse."),
  ("Quanto tempo dura a gravidez da molly?", "De 30 a 60 dias, conforme a espécie e a temperatura."),
  ("Molinésia precisa de aquecedor?", "Na maioria dos casos, sim, a menos que o ambiente mantenha a água estável entre 22 e 28 °C o ano todo."),
  ("Molinésia precisa de sal na água?", "Não como rotina. Ela precisa de minerais, medidos por GH e KH, e o sal comum não os fornece."),
  ("Molinésia e guppy podem viver juntos?", "Em geral, sim, com espaço suficiente. Os dois se reproduzem rápido e podem cruzar entre si em alguns casos.")],
 "method": "Comparamos páginas da Universidade da Flórida, do PetMD e do WebMD, com preferência pela fonte universitária. Faixas amplas de tolerância aparecem separadas das metas do dia a dia. Os nomes das variedades seguem o uso das lojas brasileiras.",
 "refs": [("Universidade da Flórida: aquário de água doce (em inglês)","https://aquatic.vetmed.ufl.edu/about-us/students/aquatic-animal-health-club/small-animal-clinical-sciences-freshwater-tank/"),("PetMD: ficha de cuidados da molly (em inglês)","https://www.petmd.com/fish/molly-fish-care-sheet"),("WebMD: o que saber sobre mollies (em inglês)","https://www.webmd.com/pets/what-to-know-about-mollies")],
}

DIMG = "/assets/discus/yellow-patterned-discus-fish.jpg"
DTAG = "🔴 Acará-disco"
DISCO = {
 "path": "/guides/discus-fish-care-requirements/",
 "keyword": "acará disco temperatura ph",
 "crumb": "Acará-disco: água e aquário",
 "card": "Temperatura, pH, litros, trocas de água, variedades e compra.",
 "group": "disco", "tag": DTAG, "image": DIMG,
 "title": "Acará-disco: temperatura ideal, pH, aquário e cuidados",
 "description": "Cuidados com o acará-disco: 28 a 30 °C, pH 6,0 a 7,0, aquário mínimo de 210 litros, trocas de água, alimentação, variedades e como comprar.",
 "h1": "Acará-disco: temperatura, pH, aquário e cuidados essenciais",
 "meta": ["🌡️ 28 a 30 °C", "📏 280 litros para 6 peixes", "💧 Nitrato abaixo de 10 ppm"],
 "toc": [("tabela","Parâmetros"),("temperatura","Temperatura"),("ph","pH e dureza"),("litros","Aquário mínimo"),("trocas","Trocas de água"),("comida","Alimentação"),("tamanho","Tamanho e vida"),("variedades","Variedades"),("compra","Como comprar"),("saude","Sinais de alerta"),("faq","Perguntas frequentes")],
 "body": """
<p>O <strong>acará-disco</strong> (<em>Symphysodon</em>) exige três coisas: <strong>água quente, de 28 a 30 °C</strong>, água muito limpa e espaço para um grupo. O aquário mínimo é de cerca de 210 litros, mas <strong>280 litros ou mais</strong> é o ponto de partida realista para seis adultos. O pH entre 6,0 e 7,0 ajuda, embora estabilidade valha mais do que um número exato.</p>
<h2 id="tabela">Parâmetros do acará-disco</h2>
""" + tb(["Parâmetro","Faixa"],
 ["Temperatura","28 a 30 °C no dia a dia; tolera até 31 °C"],
 ["pH","6,0 a 7,0"],
 ["Dureza","1 a 8 dGH"],
 ["Amônia e nitrito","Zero, sem tolerância"],
 ["Nitrato","Ideal abaixo de 10 ppm; máximo de 20 ppm"],
 ["Grupo","6 ou mais"],
 ["Tempo de vida","10 a 15 anos"]) + """
<h2 id="temperatura">Temperatura ideal do acará-disco</h2>
<p>Este é o requisito que não dá para negociar. A maioria dos peixes tropicais vive entre 24 e 26 °C, e nessa faixa o disco fica mais sujeito a estresse e doença. Mantenha de <strong>28 a 30 °C</strong>, sem queda à noite.</p>
<ul><li>Use dois aquecedores: se um falhar, o outro segura a temperatura.</li><li>Confirme com um termômetro independente.</li><li>Água quente retém menos oxigênio. Agite a superfície com a saída do filtro ou uma pedra porosa.</li><li>No verão, vigie o limite de cima: acima de 31 °C, ventile a superfície.</li></ul>
<h2 id="ph">pH e dureza</h2>
<p>Na natureza, ele vive em águas escuras da Amazônia, muito moles e ácidas. Os discos nascidos em cativeiro aceitam bem pH até 7,0 e dureza até 8 dGH. Pergunte ao vendedor quais são os parâmetros dele e comece por ali. Corrigir o pH com produtos toda semana faz mais mal do que um pH 7,0 estável. Se a sua água for muito dura, a mistura com água de osmose reversa remineralizada é o caminho mais previsível.</p>
<h2 id="litros">Aquário mínimo para acará-disco</h2>
""" + tb(["Aquário","Uso realista"],
 ["75 cm de comprimento","Só cria temporária de poucos filhotes"],
 ["210 litros","Mínimo apertado para um grupo pequeno, com manutenção rigorosa"],
 ["280 litros","Bom começo para 6 adultos"],
 ["340 litros ou mais","Grupo maior e mais liberdade no layout"]) + """
<p>O corpo é alto, então prefira aquário com boa altura e confira o volume útil na <a href="{calc}">calculadora de litros</a>. O filtro deve ter folga, fluxo suave e já estar <a href="{ciclo}">ciclado</a>: um pico curto de amônia basta para derrubar o grupo.</p>
<p><strong>Com plantas ou sem nada no fundo?</strong> O fundo nu facilita a limpeza e é o preferido de criadores. Plantas como espada-amazônica, anúbia e samambaia-de-java suportam o calor e consomem parte do nitrato, mas exigem sifonagem cuidadosa.</p>
<h2 id="trocas">Com que frequência trocar a água</h2>
<p>De <strong>25 a 30%, pelo menos duas vezes por semana</strong>. Com muitos peixes ou filhotes em crescimento, chegue a 25 a 50% dia sim, dia não. A água nova precisa estar sem cloro e na mesma temperatura. Sifone o fundo em cada troca.</p>
<h2 id="comida">Alimentação</h2>
<p>O disco precisa de muita proteína: ração própria para discos, artêmia e larvas de mosquito congeladas. Muitos criadores usam também patê de coração de boi. Ofereça de 3 a 5 porções pequenas por dia e retire as sobras em até 10 minutos, porque nessa temperatura tudo apodrece depressa.</p>
<h2 id="tamanho">Quanto cresce e quanto vive</h2>
<p>O adulto mede de 13 a 18 cm e é quase tão alto quanto comprido. Vive de 10 a 15 anos. Nitrato alto, aperto e oscilação de temperatura encurtam esse tempo.</p>
<h2 id="variedades">Variedades de acará-disco</h2>
<p>Há três espécies selvagens reconhecidas: <em>S. discus</em> (heckel), <em>S. aequifasciatus</em> e <em>S. tarzoo</em>. Os das lojas são quase sempre linhagens de cativeiro:</p>
""" + tb(["Linhagem","Aparência"],
 ["Pigeon Blood","Laranja-avermelhado com desenho claro"],
 ["Blue Diamond","Azul metálico uniforme"],
 ["Red Marlboro","Vermelho intenso"],
 ["Checkerboard","Desenho em mosaico"],
 ["Leopard Snakeskin","Pintas finas e densas"],
 ["Turquesa","Linhas onduladas azul-esverdeadas"],
 ["Golden","Amarelo-dourado"]) + """
<p>A cor não muda os cuidados. Escolha primeiro pela saúde.</p>
<h2 id="compra">Como comprar um acará-disco</h2>
<ul><li><strong>Corpo redondo.</strong> Corpo alongado indica crescimento travado.</li><li><strong>Olho proporcional.</strong> Olho grande em corpo pequeno é mau sinal.</li><li><strong>Curiosidade e apetite.</strong> Peça para vê-lo comer.</li><li><strong>Seis do mesmo tamanho</strong>, da mesma origem, de uma vez.</li><li><strong>Quarentena de 4 a 6 semanas.</strong></li></ul>
<p>Desconfie de preço muito baixo. Se estiver em dúvida sobre estar pronto, leia <a href="{discoini}">acará-disco para iniciantes</a>.</p>
<h2 id="saude">Sinais de alerta</h2>
""" + tb(["Sinal","Primeira suspeita"],
 ["Escurece e se esconde","Água ruim ou estresse: teste antes de medicar"],
 ["Respira rápido, com um lado da brânquia fechado","Vermes das brânquias"],
 ["Come e emagrece, fezes brancas","Parasitas intestinais"],
 ["Furos na cabeça","Água ruim e deficiência nutricional"]) + """
<p>Com remédios, procure um veterinário que atenda peixes. Para escolher a companhia, veja os <a href="{discomates}">peixes compatíveis com acará-disco</a>.</p>
""",
 "faq": [
  ("Qual a temperatura ideal para acará-disco?", "De 28 a 30 °C, estável dia e noite. Ele tolera até 31 °C, desde que haja boa oxigenação."),
  ("Qual o pH ideal para acará-disco?", "Entre 6,0 e 7,0. Para peixes de cativeiro, um pH estável dentro dessa faixa é mais importante do que um valor exato."),
  ("Qual o aquário mínimo para acará-disco?", "Cerca de 210 litros para um grupo pequeno, com manutenção rigorosa. Para seis adultos, o recomendado é 280 litros ou mais."),
  ("Quantos acarás-disco devo ter?", "Seis ou mais. Em dupla ou trio, um costuma ser perseguido o tempo todo."),
  ("Acará-disco é difícil de criar?", "Sim, entre os peixes de água doce é dos mais exigentes, por causa do calor, das trocas frequentes e da sensibilidade à água ruim.")],
 "method": "As faixas vêm do nosso guia em inglês. Adotamos de 28 a 30 °C como meta diária, dentro do intervalo mais amplo citado para a espécie. A classificação das espécies selvagens ainda é discutida por pesquisadores.",
 "refs": [MERCK],
}

DISCO_INI = {
 "path": "/guides/discus-fish-care/beginners/",
 "keyword": "como criar acará disco em aquário",
 "crumb": "Acará-disco para iniciantes",
 "card": "Autoavaliação, lista de compras, primeiras semanas e erros que matam.",
 "group": "disco", "tag": DTAG, "image": DIMG,
 "title": "Como criar acará-disco em aquário: guia para iniciantes",
 "description": "Quer criar acará-disco? Veja se você está pronto, a lista do que comprar, o passo a passo das primeiras semanas e os 5 erros mais comuns.",
 "h1": "Como criar acará-disco: guia honesto para iniciantes",
 "meta": ["🎓 Não é o primeiro peixe", "🛒 Lista de compras", "📅 Passo a passo"],
 "toc": [("pronto","Você está pronto?"),("dificuldade","O que é difícil"),("lista","O que comprar"),("passos","Passo a passo"),("rotina","Rotina"),("erros","Os 5 erros"),("alternativas","Por onde começar"),("faq","Perguntas frequentes")],
 "body": """
<p>Dá para <strong>criar acará-disco em aquário</strong> com sucesso, mas ele não deve ser o seu primeiro peixe. Quem já manteve um aquário saudável por <strong>pelo menos um ano</strong>, testa a água e aceita fazer trocas duas ou três vezes por semana tem boas chances. Quem está começando do zero costuma perder o grupo por água ruim e não por doença rara.</p>
<h2 id="pronto">Você está pronto? Faça o teste</h2>
<p>Responda sim ou não:</p>
<ul><li>Você já ciclou um aquário e manteve amônia e nitrito em zero por 30 dias seguidos?</li><li>Testa a água toda semana e sabe interpretar o resultado?</li><li>Passou 12 meses sem grandes perdas?</li><li>Consegue trocar de 25 a 30% da água, na temperatura certa, 2 ou 3 vezes por semana?</li><li>Tem plano para falta de energia ou aquecedor quebrado?</li></ul>
<p>Um “não” mostra o que resolver antes de gastar com os peixes. Se a primeira resposta já foi “não”, comece pela <a href="{ciclo}">ciclagem do aquário</a>.</p>
<h2 id="dificuldade">O que é difícil de verdade</h2>
""" + tb(["Tarefa","Dificuldade","Por quê"],
 ["Manter a água limpa","Alta","Nitrato baixo, com peixes que comem muita proteína"],
 ["Manter o calor","Alta","28 a 30 °C o ano todo"],
 ["Perceber doenças","Alta","O disco esconde os sintomas até o quadro avançar"],
 ["Alimentar","Média","3 a 5 porções por dia e retirada das sobras"],
 ["Escolher companheiros","Média","Poucos peixes aceitam essa temperatura"],
 ["Reproduzir","Muito alta","Exige casal, aquário próprio e tempo"]) + """
<h2 id="lista">Lista de compras</h2>
""" + tb(["Item","Mínimo"],
 ["Aquário","280 litros; 210 é o limite inferior"],
 ["Aquecedores","Dois, com termostato"],
 ["Termômetro","Separado do aquecedor"],
 ["Filtro","Canister com folga e um filtro de espuma de apoio"],
 ["Testes","Líquidos, de amônia, nitrito, nitrato e pH"],
 ["Condicionador","Que neutralize cloro e cloramina"],
 ["Comida","Ração para discos, artêmia e larva de mosquito congeladas"],
 ["Quarentena","75 a 110 litros, para 4 a 6 semanas"]) + """
<p>Some também a conta de luz e a água das trocas. Trinta por cento de 280 litros são 84 litros por troca. Antes de comprar, confirme o volume útil na <a href="{calc}">calculadora de litros</a>.</p>
<h2 id="passos">Passo a passo das primeiras semanas</h2>
<ol>
<li><strong>Monte e ligue tudo.</strong> Espere a temperatura ficar estável.</li>
<li><strong>Cicle o aquário</strong> até amônia e nitrito zerarem e o nitrato aparecer.</li>
<li><strong>Pergunte os parâmetros do criador</strong> e aproxime a sua água deles.</li>
<li><strong>Compre seis jovens do mesmo tamanho</strong>, da mesma origem.</li>
<li><strong>Faça a quarentena</strong> e observe apetite, fezes e respiração.</li>
<li><strong>Nos primeiros dias, alimente pouco</strong> e teste amônia e nitrito diariamente.</li>
<li><strong>Só pense em outros peixes</strong> quando o grupo comer bem há 4 a 6 semanas.</li>
</ol>
<h2 id="rotina">Rotina semanal</h2>
""" + tb(["Frequência","Tarefa"],
 ["Todo dia","Conferir temperatura, cor, respiração e se todos comem"],
 ["Todo dia","Retirar sobras em até 10 minutos"],
 ["2 ou 3 vezes por semana","Trocar de 25 a 30% e sifonar o fundo"],
 ["Semanal","Testar nitrato e pH antes da troca"],
 ["Mensal","Enxaguar a espuma do filtro em água do próprio aquário"]) + """
<h2 id="erros">Os 5 erros mais comuns</h2>
<ol>
<li><strong>Aquário pequeno.</strong> Em 110 litros, um grupo causa pico de amônia em dias.</li>
<li><strong>Trocas pequenas.</strong> Dez por cento por semana não acompanha o que eles sujam.</li>
<li><strong>Poucos peixes.</strong> Em dupla ou trio, um vira o alvo.</li>
<li><strong>Temperatura de aquário comunitário.</strong> A 25 °C, o disco adoece; a 29 °C, o neon é que sofre. Veja os <a href="{discomates}">companheiros adequados</a>.</li>
<li><strong>Remédio antes do teste.</strong> Peixe escuro e escondido pede teste de água. Medicar peixe estressado em água ruim costuma piorar tudo.</li>
</ol>
<h2 id="alternativas">Ainda não é a hora? Comece por aqui</h2>
<p><a href="{espada}">Peixe-espada</a> e guppies ensinam a rotina com mais margem para erro. O <a href="{band}">acará-bandeira</a> é um ciclídeo de porte parecido e bem mais tolerante, ótimo como degrau. Depois de um ano estável, volte ao disco com os <a href="{disco}">parâmetros detalhados</a>.</p>
""",
 "faq": [
  ("Acará-disco é indicado para iniciantes?", "Não como primeiro peixe. Com um ano de aquário estável e disposição para trocas frequentes, é viável."),
  ("Qual o acará-disco mais fácil de criar?", "Os nascidos em cativeiro, de criador conhecido. Nenhuma cor é claramente mais fácil do que outra."),
  ("Com quantos acarás-disco começar?", "Seis, do mesmo tamanho e da mesma origem, comprados juntos."),
  ("Posso criar acará-disco em aquário de 100 litros?", "Não é recomendado. Serve no máximo como quarentena ou cria temporária de poucos filhotes."),
  ("Quanto custa manter acará-disco?", "Varia muito por região. Calcule o aquário, dois aquecedores, filtro, testes, comida congelada, energia e água das trocas, além dos seis peixes.")],
 "method": "A autoavaliação e os erros vêm do nosso guia em inglês para iniciantes. Evitamos citar preços porque mudam por cidade, tamanho e linhagem, e não temos um levantamento atual no Brasil.",
 "refs": [],
}

DISCO_MATES = {
 "path": "/guides/discus-fish-care/tank-mates/",
 "keyword": "peixes que convivem com acará disco",
 "crumb": "Compatíveis com acará-disco",
 "card": "Os peixes que aceitam 28 a 30 °C e os que você deve evitar.",
 "group": "disco", "tag": DTAG, "image": DIMG,
 "title": "Peixes que convivem com acará-disco: 7 opções e o que evitar",
 "description": "Veja quais peixes convivem com acará-disco em água de 28 a 30 °C: cardinal, rodóstomo, coridora sterbai, ramirezi e outros. E os que não servem.",
 "h1": "Peixes que convivem com acará-disco",
 "meta": ["🌡️ Precisam aceitar 28 °C ou mais", "🐟 Cardinal é o clássico", "⏳ Só depois de 4 a 6 semanas"],
 "toc": [("lista","Melhores companheiros"),("cardinal","Cardinal ou neon?"),("fundo","Peixes de fundo"),("evitar","O que evitar"),("bandeira","E o acará-bandeira?"),("como","Como juntar"),("comida","Hora da comida"),("exemplo","Exemplo de aquário"),("faq","Perguntas frequentes")],
 "body": """
<p>Os <strong>peixes que convivem com acará-disco</strong> precisam passar em três testes: aceitar <strong>28 a 30 °C</strong> o ano todo, ser calmos e não roubar a comida. Os mais seguros são <strong>tetra cardinal, rodóstomo e coridora sterbai</strong>. A maioria dos peixes de aquário comunitário é eliminada já pela temperatura.</p>
<h2 id="lista">Melhores companheiros do acará-disco</h2>
""" + tb(["Peixe","Temperatura que aceita","Observação"],
 ["<strong>Tetra cardinal</strong>","26 a 30 °C","O companheiro clássico; cardume de 10 ou mais"],
 ["<strong>Rodóstomo</strong>","26 a 29 °C","Cardume ativo e pacífico; mantenha o disco perto de 28 °C"],
 ["<strong>Coridora sterbai</strong>","26 a 30 °C","A coridora certa para água quente"],
 ["<strong>Ramirezi</strong>","28 a 30 °C","Gosta de calor; pode defender um cantinho"],
 ["<strong>Peixe-lápis</strong> (<em>Nannostomus</em>)","24 a 29 °C","Lento e discreto, não disputa comida"],
 ["<strong>Limpa-vidro</strong> (Otocinclus)","22 a 28 °C","No limite; só se o aquário ficar em 28 °C"],
 ["<strong>Acará-bandeira altum</strong>","28 a 30 °C","Aceita o calor, mas pode ser agressivo"]) + """
<div class="callout"><strong>Mais simples é mais seguro.</strong> Um aquário só de discos, com um grupo de coridoras sterbai, dá menos problemas do que qualquer comunitário.</div>
<h2 id="cardinal">Tetra cardinal ou neon com acará-disco?</h2>
<p>Cardinal. Os dois são parecidos, mas o neon prefere de 22 a 26 °C e vive em estresse constante na água do disco. Para diferenciar na loja, olhe a faixa vermelha: no <strong>cardinal</strong>, ela vai da cabeça à cauda; no <strong>neon</strong>, só da metade do corpo para trás.</p>
<p>O cardinal vem das mesmas águas quentes e ácidas da Amazônia. Um cardume de 15 a 20 ocupa bem o meio do aquário. Compre exemplares crescidos, porque um disco adulto pode engolir os muito pequenos, e faça quarentena de 2 a 3 semanas.</p>
<h2 id="fundo">Peixes de fundo: qual coridora escolher</h2>
<p>Quase todas as coridoras preferem de 22 a 25 °C. A <strong>sterbai</strong> é a exceção. Um grupo de seis revira as sobras sem incomodar os discos. Evite bronze, panda e pimenta: podem sobreviver por um tempo, mas em estresse. Nenhum peixe de fundo substitui a sifonagem.</p>
<h2 id="evitar">Peixes que não combinam com acará-disco</h2>
""" + tb(["Peixe","Motivo"],
 ["Neon","Água quente demais para ele"],
 ["Guppy, plati e molinésia","Preferem água mais fria e mais dura"],
 ["Kinguio","Água fria; totalmente incompatível"],
 ["Oscar e ciclídeos grandes","Agressivos e vorazes"],
 ["Barbo-sumatra e tetra serpae","Mordem nadadeiras"],
 ["Barbos rápidos em geral","Comem tudo antes do disco"],
 ["Camarões pequenos","Viram comida"]) + """
<h2 id="bandeira">Acará-bandeira pode viver com acará-disco?</h2>
<p>Pode, mas é arriscado. O acará-bandeira come mais rápido, fica agressivo na desova e vive bem em água um pouco mais fria. Alguns aquaristas mantêm os dois em aquários grandes, e muitos preferem separar. Se for tentar, tenha para onde levar um dos grupos. Os cuidados dele estão no guia do <a href="{band}">acará-bandeira</a>.</p>
<h2 id="como">Como juntar sem estressar os discos</h2>
<ol><li>Estabeleça primeiro o grupo de discos e espere que comam bem por <strong>4 a 6 semanas</strong>.</li><li>Confira os <a href="{calc}">litros úteis</a>: companheiros também sujam a água.</li><li>Faça quarentena de todos os novos.</li><li>Adicione uma espécie por vez e teste amônia e nitrito nos dias seguintes.</li><li>Se os discos escurecerem ou se esconderem, retire os novos e reavalie.</li></ol>
<h2 id="comida">Hora da comida: não deixe o disco para trás</h2>
<p>O disco come devagar. Alimente os tetras em uma ponta e, em seguida, ofereça a comida dos discos na outra. Reduzir a luz acalma os tetras. Observe a barriga e a testa dos discos: se ficarem fundas, eles estão perdendo a disputa.</p>
<h2 id="exemplo">Exemplo para 280 litros</h2>
<ul><li>6 acarás-disco do mesmo tamanho.</li><li>15 tetras cardinais.</li><li>6 coridoras sterbai.</li><li>Água a 28 ou 29 °C, com trocas de 25 a 30% duas ou três vezes por semana.</li></ul>
<p>É um ponto de partida e não uma garantia. Se o nitrato passar de 10 a 20 ppm entre as trocas, há peixe ou comida demais. Os demais parâmetros estão em <a href="{disco}">cuidados com o acará-disco</a>.</p>
""",
 "faq": [
  ("Quais peixes convivem com acará-disco?", "Tetra cardinal, rodóstomo, coridora sterbai, ramirezi e peixe-lápis são os mais indicados, porque aceitam água quente e são calmos."),
  ("Acará-disco pode viver com neon?", "Não é recomendado. O neon prefere água de 22 a 26 °C. Use o tetra cardinal, que é parecido e aceita o calor."),
  ("Acará-disco pode viver com acará-bandeira?", "É possível, mas arriscado: o bandeira disputa comida e pode atacar na época da desova."),
  ("Acará-disco come camarão?", "Come os pequenos, como red cherry. A combinação não costuma durar."),
  ("Qual cascudo pode viver com acará-disco?", "Escolha uma espécie que tolere 28 °C ou mais e vigie à noite, porque alguns cascudos raspam o muco do corpo dos discos.")],
 "method": "As faixas de temperatura vêm do nosso guia em inglês, convertidas e arredondadas. O exemplo de 280 litros é uma sugestão de planejamento. O alerta sobre cascudos reflete relatos comuns de aquaristas, não um estudo.",
 "refs": [],
}

DISCO_REP = {
 "path": "/guides/discus-fish-care/breeding/",
 "keyword": "acará disco reprodução",
 "crumb": "Acará-disco: reprodução",
 "card": "Macho e fêmea, formação do casal, ovos e alevinos que comem o muco dos pais.",
 "group": "disco", "tag": DTAG, "image": DIMG,
 "title": "Acará-disco: reprodução, macho e fêmea e alevinos",
 "description": "Reprodução do acará-disco passo a passo: diferença entre macho e fêmea, como formar casal, desova, eclosão em 48 a 72 horas e cria dos alevinos.",
 "h1": "Reprodução do acará-disco: do casal aos alevinos",
 "meta": ["🥚 80 a 250 ovos", "⏱️ Eclosão em 48 a 72 horas", "🍼 Alevinos comem o muco dos pais"],
 "toc": [("sexo","Macho e fêmea"),("casal","Formação do casal"),("aquario","Aquário de reprodução"),("desova","Desova"),("ovos","Ovos"),("muco","Alevinos e o muco"),("comida","Primeira comida"),("separar","Quando separar"),("problemas","Problemas comuns"),("faq","Perguntas frequentes")],
 "body": """
<p>A <strong>reprodução do acará-disco</strong> começa com um casal que se escolheu sozinho. A fêmea põe de <strong>80 a 250 ovos</strong>, que eclodem em 48 a 72 horas. O mais curioso vem depois: nas primeiras semanas, os alevinos se alimentam do <strong>muco que cobre o corpo dos pais</strong>. É um projeto avançado. Em geral, quem tem sucesso já cria discos há 2 ou 3 anos.</p>
<h2 id="sexo">Acará-disco macho e fêmea: como diferenciar</h2>
<p>Pela aparência, quase não dá. Machos adultos podem ser um pouco maiores e ter a testa mais cheia, mas a diferença é sutil e falha com frequência. A prova mais confiável surge na desova: a fêmea tem o tubo de postura mais largo e de ponta arredondada, e o do macho é mais fino e pontudo. Por isso, desconfie de anúncios de “casal” sem histórico de desova.</p>
<h2 id="casal">Como formar um casal</h2>
<p>Crie de <strong>6 a 8 jovens juntos</strong> e espere. O casal se revela quando dois peixes nadam lado a lado, esfregam o corpo um no outro e expulsam os demais de um canto. Juntar dois adultos à força pode funcionar, mas muitas vezes termina em agressão.</p>
<h2 id="aquario">Aquário de reprodução</h2>
""" + tb(["Item","Como deve ser"],
 ["Volume","110 a 150 litros"],
 ["Temperatura","29 a 30 °C"],
 ["pH","6,0 a 6,8, com água mole"],
 ["Filtro","Só de espuma, para não sugar os alevinos"],
 ["Fundo","Sem substrato"],
 ["Local da desova","Cone de cerâmica ou tubo de PVC na vertical"],
 ["Luz","Fraca a moderada"]) + """
<p>A água mole ajuda na fecundação. Prepare e <a href="{ciclo}">cicle</a> esse aquário antes de transferir o casal. Os demais cuidados são os mesmos do <a href="{disco}">acará-disco adulto</a>.</p>
<h2 id="desova">O que acontece na desova</h2>
<ol><li>Durante 2 a 4 dias, o casal limpa o cone sem parar e fica mais agressivo.</li><li>A fêmea sobe pela superfície depositando fileiras de ovos amarelados.</li><li>O macho passa logo atrás, fecundando.</li><li>Tudo dura de 30 a 90 minutos. Depois, os dois abanam os ovos com as nadadeiras.</li></ol>
<h2 id="ovos">Da postura ao nado livre</h2>
""" + tb(["Momento","O que você vê"],
 ["0 a 48 horas","Pais abanam e retiram os ovos brancos"],
 ["48 a 72 horas","Eclosão; caudas se mexendo presas ao cone"],
 ["48 a 60 horas depois da eclosão","Alevinos nadam e vão para o corpo dos pais"],
 ["Dias 10 a 14","Começam a experimentar náuplios"],
 ["3 a 4 semanas","Aceitam alimentos finos"],
 ["6 a 8 semanas","Comem sozinhos; hora de separar"]) + """
<p>Ovo branco não vingou ou foi atacado por fungo. Alguns são esperados. Se todos embranquecerem, verifique a dureza da água e se o par é mesmo macho e fêmea: duas fêmeas também podem desovar juntas.</p>
<h2 id="muco">Por que os alevinos grudam nos pais</h2>
<p>A pele dos pais produz um muco rico em proteínas, gorduras e componentes de defesa. Nas primeiras <strong>2 a 3 semanas</strong>, ele é a base da alimentação dos filhotes. Os adultos se revezam: um sacode o corpo e passa a ninhada para o outro.</p>
<p>O seu papel é não atrapalhar. Alimente bem os pais, 4 ou 5 vezes por dia, troque de <strong>10 a 15% da água diariamente</strong>, na mesma temperatura, e evite sustos e mudança de luz.</p>
<h2 id="comida">Primeira comida dos alevinos</h2>
<p>Entre o 10º e o 14º dia, ofereça náuplios de artêmia recém-eclodidos. No começo eles ignoram; em poucos dias, caçam. Dê pouco, porque a sobra apodrece rápido nessa temperatura. Com 3 a 4 semanas, acrescente microvermes e ração para discos bem moída.</p>
<h2 id="separar">Quando separar os filhotes</h2>
<p>Entre <strong>6 e 8 semanas</strong>, ou antes, se os pais começarem a preparar outra desova ou emagrecerem. No aquário de crescimento, mantenha os mesmos parâmetros, fundo nu, filtro de espuma, de 4 a 6 refeições por dia e trocas diárias de 20 a 25%. Separe por tamanho a cada 2 ou 3 semanas, para que os maiores não travem os menores.</p>
<h2 id="problemas">Problemas comuns</h2>
""" + tb(["Problema","O que fazer"],
 ["O casal come os ovos","Comum nas primeiras 2 ou 3 desovas; reduza o movimento perto do aquário e espere"],
 ["Todos os ovos ficam brancos","Confira a dureza e se há um macho"],
 ["Alevinos não acham os pais","Diminua a luz e retire objetos que se confundam com o corpo deles"],
 ["Um dos pais agride o outro","Use uma divisória e observe"],
 ["Alevinos morrem em massa","Teste amônia e nitrito na hora"]) + """
""",
 "faq": [
  ("Como saber se o acará-disco é macho ou fêmea?", "Só há certeza na desova, pelo formato do tubo: largo e arredondado na fêmea, fino e pontudo no macho. Tamanho e testa ajudam pouco."),
  ("Quantos ovos põe um acará-disco?", "De 80 a 250 por desova, em geral."),
  ("Quanto tempo os ovos de acará-disco levam para eclodir?", "De 48 a 72 horas, com a água entre 29 e 30 °C."),
  ("O que comem os alevinos de acará-disco?", "Nas primeiras 2 a 3 semanas, o muco da pele dos pais. Depois, náuplios de artêmia e alimentos finos."),
  ("Com que idade o acará-disco se reproduz?", "Depende do crescimento. Em vez de contar meses, observe um grupo já adulto até que um par passe a defender território.")],
 "method": "Prazos, quantidades e parâmetros vêm do nosso guia em inglês sobre reprodução. A diferença no tubo de postura é um critério tradicional de criadores de ciclídeos. Os resultados variam muito entre casais.",
 "refs": [],
}
PAGES = [BANDEIRA, BAND_COMIDA, ESPADA, MOLLY, DISCO, DISCO_INI, DISCO_MATES, DISCO_REP]
