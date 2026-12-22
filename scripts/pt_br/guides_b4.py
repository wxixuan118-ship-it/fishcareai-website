"""pt-BR guides, batch 3 (2026-12-22): betta cluster.
{placeholders} are resolved to /pt-br/ paths by guides_more.py."""
from guides_b1 import tb
DATE = "2026-12-22"
IMG = "/assets/encyclopedia/real/betta-fish-wikimedia-real.jpg"
TAG = "🐟 Betta"
SF = ("Seriously Fish: Betta splendens (em inglês)", "https://www.seriouslyfish.com/species/betta-splendens/")
PETMD = ("PetMD: Betta Fish Facts (em inglês)", "https://www.petmd.com/fish/care/betta-fish-facts")
AQUEON = ("Aqueon: Betta Fish Lifespan (em inglês)", "https://www.aqueon.com/articles/betta-fish-lifespan")
MERCKW = ("Manual Veterinário Merck: faixas de referência da água (em inglês)", "https://www.merckvetmanual.com/multimedia/table/normal-reference-ranges-for-routine-water-quality-analysis")
MERCKE = ("Manual Veterinário Merck: doenças ambientais em sistemas aquáticos (em inglês)", "https://www.merckvetmanual.com/exotic-and-laboratory-animals/aquatic-systems/environmental-diseases-of-aquatic-animals-in-aquatic-systems")

HUB = {
 "path": "/guides/betta-fish-care/", "date": DATE,
 "keyword": "peixe betta como cuidar",
 "crumb": "Peixe betta: como cuidar",
 "card": "Litros, temperatura, filtro, comida e rotina semanal em um só lugar.",
 "group": "betta", "tag": TAG, "image": IMG,
 "title": "Peixe betta: como cuidar, aquário ideal, comida e frio",
 "description": "Como cuidar de peixe betta: aquário de 20 litros ou mais, água de 24 a 27 °C, filtro suave, ração certa, rotina semanal e sinais de betta doente.",
 "h1": "Peixe betta: como cuidar do jeito certo",
 "meta": ["📏 20 litros ou mais", "🌡️ 24 a 27 °C", "⏳ 2 a 5 anos"],
 "toc": [("ficha","Ficha de cuidados"),("aquario","Aquário para betta"),("beteira","E a beteira?"),("agua","Água e filtro"),("frio","Betta no frio"),("comida","Alimentação"),("rotina","Rotina de cuidados"),("companhia","Pode ter companhia?"),("doente","Betta doente"),("faq","Perguntas frequentes")],
 "body": """
<p>Para cuidar bem de um <strong>peixe betta</strong> (<em>Betta splendens</em>), você precisa de um aquário de <strong>pelo menos 20 litros</strong>, água entre <strong>24 e 27 °C</strong>, filtro de fluxo suave já ciclado, tampa e uma ração rica em proteína. O betta respira ar na superfície graças a um órgão chamado labirinto, e é daí que vem a fama de viver em qualquer pote. Respirar ar não o protege de água fria nem de amônia.</p>
<h2 id="ficha">Ficha de cuidados do betta</h2>
""" + tb(["Item","Referência"],
 ["Aquário","20 litros no mínimo; 40 litros são mais fáceis de manter estáveis"],
 ["Temperatura","24 a 27 °C, sem oscilação"],
 ["pH","6,5 a 7,8; estável vale mais do que exato"],
 ["Amônia e nitrito","Sempre zero"],
 ["Nitrato","Abaixo de 20 ppm"],
 ["Comida","3 a 5 grãos pequenos, 1 ou 2 vezes por dia"],
 ["Convivência","Um macho por aquário"],
 ["Tempo de vida","Cerca de 2 a 5 anos no total"]) + """
<h2 id="aquario">Aquário para betta: 10, 15 ou 20 litros?</h2>
<p>Aquários de 10 e 15 litros vendidos “para betta” são comuns, mas quanto menos água, mais rápido a temperatura cai e a amônia sobe. Use <strong>20 litros como mínimo</strong>. O site Seriously Fish pede uma base de 45 × 30 cm, o que dá perto de 40 litros. Se couber no espaço e no bolso, é a escolha mais tranquila.</p>
<ul><li><strong>Tampa é necessária.</strong> O betta salta. Deixe um espaço de ar entre a água e a tampa, porque ele precisa respirar na superfície.</li><li><strong>Folhas largas e macias</strong> perto da superfície servem de descanso.</li><li><strong>Nada pontudo.</strong> Planta de plástico duro e enfeite áspero rasgam as nadadeiras.</li></ul>
<p>Confira o volume real do seu aquário na <a href="{calc}">calculadora de litros</a>. Se vai começar do zero, siga o passo a passo de <a href="{montar}">como montar um aquário</a>.</p>
<h2 id="beteira">Betta em beteira ou pote: dá certo?</h2>
<p>Como moradia fixa, não. Na beteira não cabem direito aquecedor e filtro, e o resíduo do próprio peixe se concentra em poucos dias. Se o seu betta está em uma agora, não precisa entrar em pânico: monte e cicle um aquário adequado e, enquanto isso, faça trocas parciais frequentes com água sem cloro e na mesma temperatura.</p>
<h2 id="agua">Água e filtro</h2>
<p>Faça a <a href="{ciclo}">ciclagem</a> antes de trazer o peixe. O betta de cauda longa se cansa em correnteza: prefira filtro de esponja ou desvie a saída do filtro para o vidro. Toda semana, troque de <strong>25 a 30% da água</strong>, sempre com anticloro. Se o teste mostrar qualquer amônia, veja <a href="{amonia}">como baixar a amônia do aquário</a>.</p>
<h2 id="frio">Como cuidar do betta no frio</h2>
<p>Abaixo de 24 °C, o betta come menos, fica parado e adoece com mais facilidade. No inverno do Sul e do Sudeste, ou em casa com ar-condicionado, a água de um aquário pequeno acompanha o ambiente. A solução é um <strong>aquecedor com termostato</strong> e um termômetro separado. A potência certa e como aquecer sem choque estão em <a href="{bettatemp}">temperatura ideal do betta</a>.</p>
<h2 id="comida">O que dar de comer</h2>
<p>A base é ração própria para betta, com peixe ou inseto como primeiro ingrediente. Dáfnia, artêmia e larva de mosquito congeladas entram algumas vezes por semana. Ele tem estômago pequeno, e comida demais é o erro mais comum. As porções e um cardápio semanal estão em <a href="{bettafood}">o que o peixe betta come</a>.</p>
<h2 id="rotina">Rotina de cuidados</h2>
""" + tb(["Quando","O que fazer"],
 ["Todo dia","Conferir a temperatura, ver se ele nada e come normalmente e tirar sobras"],
 ["Toda semana","Testar amônia, nitrito e nitrato; trocar 25 a 30% da água; sifonar o fundo"],
 ["Todo mês","Enxaguar a esponja do filtro na água retirada do aquário, nunca na torneira"]) + """
<h2 id="companhia">O betta pode ter companhia?</h2>
<p>Dois machos juntos brigam até se ferir, e macho com fêmea só se encontram para reproduzir, com supervisão. Com outras espécies, depende do espaço e do temperamento do seu peixe. Veja a lista de <a href="{betta}">peixes compatíveis com betta</a> por litros. Em dúvida sobre o sexo do seu, confira <a href="{bettasexo}">betta macho e fêmea: diferenças</a>. Viver sozinho não faz mal a ele.</p>
<h2 id="doente">Betta doente: como saber</h2>
<ul><li>Para de comer por vários dias.</li><li>Nadadeiras fechadas, desfiadas ou encurtando: pode ser <a href="{podridao}">podridão das nadadeiras</a>.</li><li>Pontinhos brancos como sal: veja <a href="{ictio}">íctio</a>.</li><li>Barriga inchada com escamas arrepiadas, como uma pinha: é grave.</li><li>Respiração acelerada ou deitado no fundo o dia inteiro.</li></ul>
<p>Antes de comprar remédio, <strong>teste a água e olhe o termômetro</strong>. Boa parte dos problemas começa ali.</p>
""",
 "faq": [
  ("Quantos litros precisa um peixe betta?", "Pelo menos 20 litros. Com 40 litros, a temperatura e a água ficam mais estáveis e a manutenção fica mais fácil."),
  ("Peixe betta precisa de filtro?", "Um filtro de fluxo suave é o recomendado. Ele abriga as bactérias que eliminam amônia e nitrito. O betta respira ar, mas a água suja continua fazendo mal."),
  ("Peixe betta precisa de aquecedor?", "Sim, sempre que a água puder ficar abaixo de 24 °C, inclusive à noite. Na maior parte do país isso acontece em algum momento do ano."),
  ("Aquário para betta precisa de tampa?", "Precisa. O betta salta. Mantenha um espaço de ar entre a água e a tampa para ele respirar na superfície."),
  ("De quanto em quanto tempo trocar a água do betta?", "Em aquário filtrado e ciclado, troque 25 a 30% por semana, com água sem cloro e na mesma temperatura. Evite trocar tudo de uma vez.")],
 "method": "Este guia adapta o nosso material em inglês sobre betta. Volumes foram convertidos de galões e arredondados. As fontes trazem expectativas de vida um pouco diferentes; por isso usamos uma faixa. O conteúdo é educativo e não substitui um veterinário.",
 "refs": [SF, PETMD, AQUEON],
}

FOOD = {
 "path": "/guides/betta-fish-care/feeding/", "date": DATE,
 "keyword": "o que o peixe betta come",
 "crumb": "O que o peixe betta come",
 "card": "Quantos grãos por dia, cardápio da semana e quanto ele aguenta sem comer.",
 "group": "betta", "tag": TAG, "image": IMG,
 "title": "O que o peixe betta come: ração, vivos e quantos grãos",
 "description": "O peixe betta come ração rica em proteína, artêmia, dáfnia e larvas. Veja quantos grãos dar por dia, o que dar sem ração e quanto ele fica sem comer.",
 "h1": "O que o peixe betta come e quanto dar por dia",
 "meta": ["🥩 Carnívoro", "🍽️ 3 a 5 grãos por refeição", "📅 1 dia de jejum por semana"],
 "toc": [("come","O que ele come"),("quanto","Quantos grãos por dia"),("cardapio","Cardápio da semana"),("racao","Como escolher a ração"),("semracao","O que dar sem ração"),("nao","O que evitar"),("naocome","Betta não quer comer"),("inchado","Barriga inchada"),("viagem","Quanto tempo sem comer"),("faq","Perguntas frequentes")],
 "body": """
<p>O peixe betta é <strong>carnívoro</strong>. Em casa, a base é uma <strong>ração própria para betta</strong>: de <strong>3 a 5 grãos pequenos, uma ou duas vezes por dia</strong>, tudo comido em até 2 minutos. Artêmia, dáfnia e larva de mosquito (bloodworm) completam o cardápio algumas vezes por semana, e um dia de jejum ajuda a evitar excesso.</p>
<h2 id="come">O que o betta come na natureza e no aquário</h2>
<p>Na natureza, ele caça na superfície: insetos que caem na água, larvas de mosquito, pequenos crustáceos e zooplâncton. O Seriously Fish indica dáfnia, artêmia e larvas de quironomídeos no aquário e deixa um aviso: as espécies de betta têm tendência à obesidade.</p>
<h2 id="quanto">Quantos grãos de ração por dia</h2>
""" + tb(["Item","Recomendação"],
 ["Porção","3 a 5 grãos pequenos por refeição"],
 ["Frequência","1 ou 2 vezes por dia"],
 ["Tempo","Tudo comido em até 2 minutos"],
 ["Sobras","Retire em até 5 minutos"],
 ["Jejum","1 dia por semana"]) + """
<p>O estômago dele tem mais ou menos o tamanho do olho. Se os grãos da sua marca são grandes, dê menos. Ele vai pedir comida sempre que você chegar perto, e isso não significa fome.</p>
<h2 id="cardapio">Cardápio da semana</h2>
""" + tb(["Dia","Manhã","Noite"],
 ["Segunda, quarta e sexta","3 grãos","3 grãos"],
 ["Terça e quinta","3 grãos","2 ou 3 larvas de mosquito ou artêmias congeladas"],
 ["Sábado","3 grãos","Dáfnia congelada"],
 ["Domingo","Jejum","Jejum"]) + """
<p>Descongele a porção em um copinho com água do aquário. Um cubo inteiro é comida para vários dias e suja a água de uma vez.</p>
<h2 id="racao">Como escolher a ração</h2>
<ul><li><strong>Primeiro ingrediente:</strong> peixe, farinha de peixe ou larva de inseto, e não trigo, milho ou soja.</li><li><strong>Proteína bruta:</strong> 40% ou mais no rótulo.</li><li><strong>Grão pequeno:</strong> se ele pega e cospe várias vezes, o grão pode estar grande.</li><li><strong>Embalagem pequena e na validade:</strong> um pote que dura dois anos perde vitaminas pelo caminho.</li></ul>
<h2 id="semracao">O que dar para o betta comer além de ração</h2>
<p>Se a ração acabou, estas são as opções que fazem sentido para um carnívoro:</p>
<ul><li>Dáfnia, artêmia ou larva de mosquito, congeladas ou vivas, de origem confiável.</li><li>Microvermes e drosófilas sem asas, usados por criadores.</li><li><strong>Nenhuma comida por um dia ou dois.</strong> Para um adulto saudável, isso é melhor do que improvisar.</li></ul>
<p>Evite pegar larvas em água parada na rua: podem trazer parasitas ou veneno. Também não deixe recipientes criando mosquito em casa, por causa da dengue.</p>
<h2 id="nao">O que evitar</h2>
<ul><li><strong>Ração em flocos comum como base.</strong> Quase sempre é feita para onívoros e tem muito cereal. Serve só em uma emergência.</li><li><strong>Pão, arroz, biscoito e carne temperada.</strong> Não alimentam o betta e estragam a água.</li><li><strong>Bloco de férias.</strong> Ele se desfaz, suja aquários pequenos, e o betta quase não come.</li></ul>
<h2 id="naocome">Betta não quer comer: o que verificar</h2>
<ol><li><strong>Temperatura.</strong> Abaixo de uns 23 °C, o apetite cai bastante. Veja a <a href="{bettatemp}">temperatura ideal</a>.</li><li><strong>Mudança recente.</strong> Um betta recém-chegado pode recusar comida por 2 a 5 dias.</li><li><strong>Água.</strong> Teste amônia e nitrito antes de trocar de ração.</li><li><strong>Tamanho do grão.</strong> Quebre ou ofereça larva congelada.</li><li><strong>Doença.</strong> Apatia, nadadeiras fechadas ou postura estranha apontam para isso.</li></ol>
<p>Passou de uma semana sem comer, ou a barriga ficou funda? Já não é frescura: procure ajuda.</p>
<h2 id="inchado">Barriga inchada depois de comer</h2>
<p>Barriga redonda e falta de fezes por três dias ou mais sugerem excesso de comida. Faça <strong>jejum de 2 a 3 dias</strong> e depois ofereça dáfnia, que tem mais fibra. Muita gente usa um pedacinho de ervilha cozida e sem casca.</p>
<div class="callout callout-warn"><strong>Escamas arrepiadas não são prisão de ventre.</strong> Se o corpo inchou e as escamas abriram como uma pinha, é hidropisia, um sinal de falha interna. Jejum não resolve: fale com um veterinário que atenda peixes.</div>
<h2 id="viagem">Quanto tempo o betta fica sem comer?</h2>
<p>Um adulto saudável passa <strong>5 a 7 dias</strong> sem comida em um aquário ciclado e aquecido. Em uma viagem curta, é mais seguro não alimentar do que pedir a alguém sem prática. Para ausências maiores, deixe as porções já separadas em um porta-comprimidos.</p>
<p>O resto da rotina está em <a href="{bettahub}">peixe betta: como cuidar</a>.</p>
""",
 "faq": [
  ("Quantos grãos de ração dar para o betta por dia?", "De 3 a 5 grãos pequenos por refeição, uma ou duas vezes por dia, comidos em até 2 minutos. Faça um dia de jejum por semana."),
  ("O que o peixe betta come sem ser ração?", "Dáfnia, artêmia e larvas de mosquito, congeladas ou vivas, de origem confiável. Se não tiver, um adulto saudável fica bem um ou dois dias sem comer."),
  ("Peixe betta pode comer pão?", "Não é recomendado. O betta é carnívoro, o pão não o alimenta e ainda suja a água."),
  ("Quantos dias o betta fica sem comer?", "Um adulto saudável aguenta de 5 a 7 dias em aquário aquecido e ciclado. Não faça jejuns longos de propósito."),
  ("O que acontece se o betta comer muito?", "Pode ter obesidade, inchaço e prisão de ventre, e as sobras viram amônia. Faça jejum de 2 a 3 dias e reduza a porção.")],
 "method": "As espécies de alimento e o alerta de obesidade vêm do Seriously Fish. Porções, jejum e cardápio são orientação prática do nosso guia em inglês, e não números de um estudo. Não testamos marcas de ração. O conteúdo não substitui um veterinário.",
 "refs": [SF, PETMD],
}

TEMP = {
 "path": "/guides/betta-fish-care/temperature/", "date": DATE,
 "keyword": "temperatura ideal peixe betta",
 "crumb": "Temperatura do betta",
 "card": "Mínima, máxima, potência do aquecedor e como esquentar sem choque.",
 "group": "betta", "tag": TAG, "image": IMG,
 "title": "Temperatura ideal para peixe betta: mínima, máxima e frio",
 "description": "A temperatura ideal para peixe betta é de 24 a 27 °C. Veja a mínima e a máxima, quantos watts de aquecedor usar e o que fazer se a água esfriar.",
 "h1": "Temperatura ideal da água para peixe betta",
 "meta": ["🌡️ 24 a 27 °C", "⚡ 25 W para 20 litros", "🐌 No máximo 1 °C por hora"],
 "toc": [("ideal","Temperatura ideal"),("tabela","Mínima e máxima"),("aquecedor","Quantos watts"),("instalar","Onde instalar"),("semaquecedor","Sem aquecedor"),("corrigir","Água fria: como corrigir"),("calor","Água quente demais"),("amonia","Calor e amônia"),("troca","Na troca de água"),("faq","Perguntas frequentes")],
 "body": """
<p>A temperatura ideal para peixe betta é de <strong>24 a 27 °C</strong>, e entre <strong>25 e 27 °C</strong> ele costuma ficar mais ativo e comer melhor. Tão importante quanto o número é não oscilar: use um aquecedor com termostato e confira com um termômetro separado.</p>
<h2 id="ideal">Por que o betta precisa de água morna</h2>
<p>Ele é um peixe tropical e não produz o próprio calor. Em água fria, digestão e defesas ficam lentas. O Seriously Fish registra uma tolerância mais larga, de <strong>22 a 30 °C</strong>. Essa é a faixa que a espécie suporta; a de 24 a 27 °C é a que recomendamos para o dia a dia, com folga dos dois lados.</p>
<h2 id="tabela">Temperatura mínima e máxima</h2>
""" + tb(["Água","O que esperar"],
 ["Abaixo de 20 °C","Perigo: muito parado, para de comer, adoece com facilidade"],
 ["20 a 23 °C","Frio: menos atividade e apetite"],
 ["24 a 27 °C","Ideal"],
 ["28 a 29 °C","Aceitável por pouco tempo, como em alguns tratamentos"],
 ["Acima de 29 °C","Quente demais para manter: menos oxigênio e estresse"]) + """
<p>O frio costuma agir devagar. O peixe não morre na primeira noite a 20 °C, mas passa semanas quieto, sem apetite e mais exposto a doenças como a <a href="{podridao}">podridão das nadadeiras</a>.</p>
<h2 id="aquecedor">Quantos watts de aquecedor usar</h2>
""" + tb(["Aquário","Ambiente até 5 °C mais frio que a água","Ambiente cerca de 10 °C mais frio"],
 ["20 litros","25 W","50 W"],
 ["40 litros","50 W","100 W"],
 ["80 litros","100 W","200 W, de preferência em dois aparelhos"]) + """
<p>A conta é de cerca de <strong>1,3 W por litro</strong>, e o dobro em lugares bem frios. Escolha um modelo com <strong>termostato regulável</strong>. Os de temperatura fixa não permitem corrigir uma diferença de 2 ou 3 graus. Confira também a voltagem da sua tomada, 127 ou 220 V.</p>
<h2 id="instalar">Onde instalar</h2>
<ul><li>Perto da saída do filtro, para a água quente circular.</li><li>Termômetro do lado oposto. Se os dois lados marcam igual, a mistura está boa.</li><li>Submerso conforme o manual, porque ligar fora da água pode quebrar o vidro.</li><li>Desligue da tomada antes de trocar a água e espere esfriar.</li><li>Observe por um dia antes de colocar o peixe: o botão do aparelho pode errar alguns graus.</li></ul>
<h2 id="semaquecedor">Dá para manter betta sem aquecedor?</h2>
<p>Só onde a <strong>água</strong> fica entre 24 e 27 °C dia e noite, o ano inteiro. Meça durante uma semana, logo cedo, que é a hora mais fria. Lâmpada não serve de aquecedor: esquenta de dia, apaga à noite e cria justamente a oscilação que você quer evitar.</p>
<h2 id="corrigir">A água esfriou: o que fazer</h2>
<ol><li>Não jogue água quente no aquário.</li><li>Ligue o aquecedor e suba <strong>no máximo 1 °C por hora</strong>; um ou dois graus de cada vez ao longo do dia é mais seguro.</li><li>Faltou luz? Enrole o aquário em uma toalha ou cobertor, sem tampar a entrada de ar.</li><li>Dê pouca comida até a água voltar a 24 °C.</li><li>Nos dias seguintes, procure pontos brancos: queda brusca favorece o <a href="{ictio}">íctio</a>.</li></ol>
<h2 id="calor">E no calor de verão?</h2>
<p>Se a água passar de 29 °C, tire o aquário do sol, abra a tampa com uma tela por cima, aponte um ventilador para a superfície e aumente a aeração. Um saco fechado com água fria boiando ajuda a baixar aos poucos. Não coloque gelo direto.</p>
<h2 id="amonia">Calor torna a amônia mais perigosa</h2>
<p>O teste comum mede a amônia total. A parte tóxica dela cresce com o <strong>pH</strong> e com a <strong>temperatura</strong>. Uma leitura pequena, em água quente e alcalina, preocupa mais do que a mesma leitura em água ácida. Por isso, em aquário de betta, qualquer amônia pede ação. Veja <a href="{amonia}">como baixar a amônia</a>.</p>
<h2 id="troca">Temperatura na troca de água</h2>
<p>Iguale a água nova à do aquário com o termômetro. A mão não percebe bem uma diferença de 2 ou 3 graus. Depois confira o restante dos cuidados em <a href="{bettahub}">peixe betta: como cuidar</a>.</p>
""",
 "faq": [
  ("Qual a temperatura ideal para peixe betta?", "De 24 a 27 °C, estável. Entre 25 e 27 °C ele costuma ficar mais ativo."),
  ("Qual a temperatura mínima que o betta suporta?", "O Seriously Fish cita tolerância a partir de 22 °C, mas isso não é o ideal. Mantenha 24 °C ou mais; abaixo de 20 °C há risco sério."),
  ("Qual a temperatura máxima para betta?", "Até 27 °C no dia a dia. De 28 a 29 °C, só por pouco tempo. Acima disso há menos oxigênio e estresse pelo calor."),
  ("Quantos watts de aquecedor para um aquário de 20 litros?", "25 W bastam se o ambiente fica até 5 °C mais frio que a água. Em lugar muito frio, use 50 W com termostato."),
  ("Betta sente frio?", "Ele perde atividade e apetite quando a água esfria e adoece com mais facilidade. Betta parado no inverno: olhe primeiro o termômetro.")],
 "method": "A tolerância de 22 a 30 °C vem do Seriously Fish. O limite de cerca de 1 °C por hora e a relação entre pH, calor e amônia seguem o Manual Merck. As potências são uma regra prática convertida de galões; siga sempre o manual do aparelho.",
 "refs": [SF, MERCKE, MERCKW],
}

LIFE = {
 "path": "/guides/how-long-do-betta-fish-live/", "date": DATE,
 "keyword": "peixe betta vive quanto tempo",
 "crumb": "Quanto tempo vive um betta",
 "card": "Quantos anos esperar, o que encurta a vida e sinais de velhice.",
 "group": "betta", "tag": TAG, "image": IMG,
 "title": "Peixe betta vive quanto tempo? Anos, idade e velhice",
 "description": "O peixe betta vive de 2 a 5 anos, em geral perto de 3. Veja quanto vive no aquário, na beteira e na água fria, e como saber se o betta está velho.",
 "h1": "Quanto tempo vive um peixe betta?",
 "meta": ["⏳ 2 a 5 anos", "📅 Muitos chegam a 3 ou 4", "🏠 O aquário faz diferença"],
 "toc": [("resposta","Resposta direta"),("onde","Por tipo de aquário"),("compra","A idade na compra"),("macho","Macho, fêmea e cor"),("frio","Na água fria"),("mais","Como viver mais"),("velho","Betta velho"),("limites","Sem comer, fora d'água"),("faq","Perguntas frequentes")],
 "body": """
<p>Um peixe betta vive <strong>de 2 a 5 anos</strong>. Em aquário aquecido, filtrado e bem cuidado, muitos chegam a <strong>3 ou 4 anos</strong>. Passar dos 5 é possível, mas é exceção.</p>
<h2 id="resposta">Por que as fontes dão números diferentes</h2>
<p>O PetMD fala em 3 a 5 anos. A Aqueon, em cerca de 2 a 4, e trata 5 anos como idade avançada. As faixas se cruzam porque genética, criação, água, comida e estresse mudam o resultado. Não é um prazo garantido.</p>
<h2 id="onde">Quanto vive no aquário e na beteira</h2>
""" + tb(["Situação","O que esperar"],
 ["Beteira ou pote sem aquecimento","Em geral menos, e de forma imprevisível: frio e amônia desgastam o peixe"],
 ["20 litros com filtro e aquecedor","Muitas vezes 3 a 4 anos"],
 ["40 litros com plantas","A água muda mais devagar, o que facilita chegar lá"],
 ["Betta comprado já adulto","Desconte a idade que ele já tinha"]) + """
<h2 id="compra">A conta começa antes da compra</h2>
<p>O betta da loja não é filhote. Para mostrar cor e nadadeira, ele já tem alguns meses, e quase nunca se sabe a idade exata. Um peixe que viveu mais dois anos na sua casa pode ter tido uma <strong>vida normal</strong>. Se comprar de criador, pergunte a data de nascimento.</p>
<p>Na escolha, procure olhos claros, respiração calma, nadadeiras abertas e reação quando você se aproxima.</p>
<h2 id="macho">Macho, fêmea, azul ou vermelho: muda algo?</h2>
<p>Não encontramos dados confiáveis que deem uma vida maior ou menor por <strong>cor</strong> ou por <strong>sexo</strong>. Betta azul, vermelho, macho ou fêmea: use a mesma faixa de 2 a 5 anos. O que pesa é a linhagem e o cuidado. Caudas muito longas pedem fluxo mais fraco e lugares para descansar.</p>
<h2 id="frio">Quanto tempo vive em água fria</h2>
<p>Não existe um prazo confiável. Uma queda breve é diferente de meses em água fria, que reduz apetite e defesas. Se o seu está no frio, suba a temperatura aos poucos até <strong>24 a 27 °C</strong> e teste a amônia. O passo a passo está em <a href="{bettatemp}">temperatura ideal do betta</a>.</p>
<h2 id="mais">O que ajuda o betta a viver mais</h2>
<ol><li>Aquário de 20 litros ou mais, <a href="{ciclo}">ciclado</a> antes de ele chegar.</li><li>Aquecedor com termostato.</li><li>Filtro suave.</li><li>Troca de 25 a 30% da água por semana, com anticloro.</li><li>Porções pequenas: veja <a href="{bettafood}">o que o betta come</a>.</li><li>Folhas largas para descansar perto da superfície.</li><li>Nenhum outro betta e nenhum vizinho que morda nadadeiras.</li></ol>
<h2 id="velho">Como saber se o betta está velho</h2>
<p>É normal que, com o tempo, ele descanse mais, nade devagar, perca um pouco da cor e erre a comida de vez em quando. Para ajudar, diminua a correnteza, ponha folhas perto da superfície e prefira um aquário mais raso.</p>
<div class="callout callout-warn"><strong>Isto não é velhice:</strong> boca aberta na superfície de repente, escamas arrepiadas, pontos brancos, barriga muito inchada ou ficar deitado no fundo o dia inteiro. Teste a água na hora.</div>
<h2 id="limites">Quanto tempo vive sem comer ou fora d'água</h2>
<p><strong>Sem comer:</strong> um adulto saudável passa de 5 a 7 dias, desde que a água esteja quente e limpa. <strong>Fora d'água:</strong> não há um tempo seguro. O labirinto permite respirar ar, mas as brânquias e a pele precisam ficar úmidas. Se ele pulou, devolva ao aquário com as mãos molhadas o quanto antes, mesmo que pareça imóvel, e use tampa.</p>
<p>O guia completo é <a href="{bettahub}">peixe betta: como cuidar</a>.</p>
""",
 "faq": [
  ("Peixe betta vive quantos anos?", "De 2 a 5 anos. Com aquário aquecido, filtrado e água limpa, muitos chegam a 3 ou 4."),
  ("Quanto tempo vive um betta macho?", "A mesma faixa da fêmea: 2 a 5 anos. Não encontramos dados confiáveis que separem os sexos."),
  ("Quanto tempo vive um betta azul?", "A cor não define a duração da vida. Use a mesma referência de 2 a 5 anos."),
  ("Quanto tempo o betta vive depois de comprado?", "Depende da idade na compra. Como ele já costuma ter alguns meses, dois ou três anos em casa podem ser uma vida normal."),
  ("O betta pode viver 10 anos?", "Não é uma expectativa realista. Passar de 5 anos já é incomum.")],
 "method": "Comparamos as faixas do PetMD e da Aqueon e mostramos a diferença entre elas. As estimativas por tipo de aquário são prática comum de aquaristas, e não resultado de estudo controlado.",
 "refs": [PETMD, AQUEON],
}

SEX = {
 "path": "/guides/betta-fish-care/male-vs-female/", "date": DATE,
 "keyword": "betta macho e fêmea",
 "crumb": "Betta macho e fêmea",
 "card": "Barba, ponto de ovos e nadadeiras: como identificar e se podem ficar juntos.",
 "group": "betta", "tag": TAG, "image": IMG,
 "title": "Betta macho e fêmea: diferenças e se podem ficar juntos",
 "description": "Como identificar betta macho e fêmea pela barba, pelo ponto branco de ovos e pelas nadadeiras, inclusive no plakat, e se o casal pode ficar junto.",
 "h1": "Betta macho e fêmea: como identificar",
 "meta": ["♂ Barba maior", "♀ Ponto branco na barriga", "🔍 Mais seguro após 10 a 12 semanas"],
 "toc": [("rapido","Resposta rápida"),("tabela","Tabela de diferenças"),("barba","A barba"),("ovo","O ponto de ovos"),("nadadeiras","Nadadeiras"),("plakat","Plakat"),("cor","Cor e listras"),("ninho","Ninho de bolhas"),("juntos","Podem ficar juntos?"),("cuidados","Cuidados mudam?"),("faq","Perguntas frequentes")],
 "body": """
<p id="rapido">Para saber se o betta é macho ou fêmea, olhe três coisas juntas: a <strong>barba</strong> sob a tampa da brânquia (grande no macho), o <strong>ponto branco</strong> na barriga (na fêmea adulta) e o <strong>tamanho das nadadeiras</strong>. Só a nadadeira engana, porque existe macho de cauda curta. E não, <strong>o casal não deve morar junto</strong>.</p>
<h2 id="tabela">Diferenças entre betta macho e fêmea</h2>
""" + tb(["Sinal","Macho","Fêmea","Confiança"],
 ["Barba (membrana sob o opérculo)","Grande, muitas vezes visível em repouso","Pequena, aparece mais quando ela se arma","Alta"],
 ["Ponto de ovos","Ausente","Pontinho branco entre as ventrais e a anal","Alta em adultas"],
 ["Nadadeiras","Longas; a anal termina em ponta","Curtas; a anal é mais reta","Alta no véu, baixa no plakat"],
 ["Corpo","Mais comprido e fino","Mais curto e arredondado","Média"],
 ["Ninho de bolhas","Faz com frequência","Raro","Média"],
 ["Cor","Geralmente mais forte","Nem sempre mais apagada","Baixa"]) + """
<h2 id="barba">A barba: o sinal que serve para quase todos</h2>
<p>Veja o peixe de lado, parado. No macho, uma faixa escura costuma aparecer logo atrás da tampa da brânquia, como a gola de uma camisa. Na fêmea, a membrana é fina e fica escondida. Se não der para ver, mostre um espelho por <strong>poucos segundos</strong>: o macho abre uma barba larga e escura. Não deixe o espelho ali; ficar armado por muito tempo é estresse.</p>
<h2 id="ovo">O ponto branco da fêmea</h2>
<p>É o ovipositor, por onde saem os ovos. Parece um grão branco na parte de baixo do corpo, entre as nadadeiras ventrais e a anal, e costuma surgir entre 9 e 12 semanas. Olhe de lado ou um pouco de baixo, com boa luz.</p>
<ul><li>Alguns machos jovens têm uma marquinha parecida. Se a barba é grande, confie na barba.</li><li>Em bettas pretos, cobre ou dragão, o ponto pode ficar invisível.</li><li>Não ver o ponto, sozinho, não prova que é macho.</li></ul>
<h2 id="nadadeiras">Nadadeiras: fácil no véu, difícil no resto</h2>
<p>No betta véu, o mais vendido, o macho tem cauda longa e caída, e a fêmea tem tudo curto. Se você só consegue ver uma nadadeira, escolha a <strong>anal</strong>, embaixo: no macho ela termina em ponta; na fêmea, a borda é mais reta.</p>
<h2 id="plakat">Betta plakat macho e fêmea</h2>
<p>O plakat macho tem nadadeira curta por seleção, e por isso é o mais vendido por engano como fêmea. Vá direto à barba e depois ao ponto de ovos. Nas variedades orelha-de-elefante, as peitorais grandes aparecem nos dois sexos. Veja as variedades em <a href="{tiposb}">tipos de betta</a>.</p>
<h2 id="cor">Cor e listras confundem</h2>
<p>Hoje existem fêmeas tão coloridas quanto os machos. Já as listras dizem outra coisa:</p>
<ul><li><strong>Barras verticais claras</strong> em uma fêmea: pronta para reproduzir.</li><li><strong>Listras horizontais escuras</strong>, em qualquer sexo: estresse. Confira água, temperatura e vizinhos.</li></ul>
<h2 id="ninho">Fez ninho de bolhas: é macho?</h2>
<p>Muito provavelmente. O macho monta a espuma na superfície mesmo sem fêmea por perto. Algumas fêmeas fazem ninhos pequenos, então confirme pela barba. Não fazer ninho não significa nada, sobretudo com correnteza.</p>
<h2 id="juntos">Betta macho e fêmea podem ficar juntos?</h2>
<p><strong>Não como moradia.</strong> O macho persegue e pode ferir a fêmea até a morte. Eles só se encontram para a desova, em um aquário preparado, com o dono observando, e são separados logo depois.</p>
<ul><li><strong>Dois machos:</strong> nunca no mesmo espaço.</li><li><strong>Só fêmeas:</strong> um grupo pode funcionar em aquário grande, com muitas plantas e observação diária, mas também há brigas. Não é um projeto para iniciantes.</li><li><strong>Outras espécies:</strong> veja os <a href="{betta}">peixes compatíveis com betta</a>.</li></ul>
<h2 id="cuidados">Os cuidados mudam?</h2>
<p>Quase nada. Temperatura, comida e aquário mínimo são iguais. O macho de cauda longa sofre mais com correnteza e enfeites ásperos. Siga o guia <a href="{bettahub}">peixe betta: como cuidar</a>.</p>
""",
 "faq": [
  ("Como saber se o betta é macho ou fêmea?", "Olhe a barba sob a tampa da brânquia, o ponto branco na barriga e as nadadeiras. Barba grande indica macho; ponto branco com barba pequena indica fêmea."),
  ("Betta macho e fêmea podem ficar juntos?", "Não de forma permanente. Eles só devem se encontrar para reproduzir, com supervisão, e ser separados depois."),
  ("Betta fêmea briga?", "Briga. Fêmeas também são territoriais e se armam para rivais. Muitas vivem bem sozinhas."),
  ("Com quantos meses dá para saber o sexo do betta?", "A partir de 10 a 12 semanas fica mais seguro. Antes disso, é palpite."),
  ("Betta plakat de cauda curta é fêmea?", "Não necessariamente. O plakat macho também tem cauda curta. Confira a barba.")],
 "method": "O dimorfismo da espécie foi conferido no Seriously Fish. A ordem de confiança dos sinais é uma avaliação prática do nosso guia em inglês.",
 "refs": [SF],
}
PAGES = [HUB, FOOD, TEMP, LIFE, SEX]
