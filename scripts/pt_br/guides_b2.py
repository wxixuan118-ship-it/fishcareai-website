"""pt-BR guides, batch 2 (2026-12-12): oscar (apaiari) cluster.
{placeholders} are resolved to /pt-br/ paths by guides_more.py."""
from guides_b1 import tb
IMG = "/assets/encyclopedia/real/oscar-fish-wikimedia-real.jpg"
TAG = "🐟 Oscar (apaiari)"
MERCK = ("Manual Veterinário Merck: doenças de peixes (em inglês)", "https://www.merckvetmanual.com/all-other-pets/fish/disorders-and-diseases-of-fish")

OSCAR = {
 "path": "/guides/oscar-fish-care/",
 "keyword": "peixe oscar",
 "crumb": "Peixe oscar: cuidados",
 "card": "Litros, filtro, companheiros e rotina para criar o apaiari em aquário.",
 "group": "oscar", "tag": TAG, "image": IMG,
 "title": "Peixe oscar: cuidados, litros do aquário e companheiros",
 "description": "Como criar o peixe oscar (apaiari): aquário a partir de 280 litros, 23 a 27 °C, filtro, ração, companheiros, comportamento e reprodução.",
 "h1": "Peixe oscar: como criar o apaiari em aquário",
 "meta": ["📏 A partir de 280 litros", "🌡️ 23 a 27 °C", "⏳ 10 a 15 anos ou mais"],
 "toc": [("ficha","Ficha do oscar"),("litros","Quantos litros"),("filtro","Filtro e troca de água"),("comida","Alimentação"),("companhia","Companheiros"),("comportamento","Comportamento"),("reproducao","Reprodução"),("custo","Quanto custa manter"),("alerta","Sinais de alerta"),("faq","Perguntas frequentes")],
 "body": """
<p>O <strong>peixe oscar</strong> (<em>Astronotus ocellatus</em>) é um ciclídeo grande, inteligente e nativo da bacia amazônica, onde é conhecido como <strong>apaiari</strong> ou acará-açu. Na loja ele tem 5 cm. Em um ano, passa de 23 cm, e adulto chega a 35 cm. Por isso, um oscar precisa de <strong>pelo menos 280 litros</strong>, filtro forte, tampa firme e um dono disposto a trocar muita água.</p>
<h2 id="ficha">Ficha de cuidados do oscar</h2>
""" + tb(["Item","Referência"],
 ["Aquário para um adulto","280 litros, no mínimo"],
 ["Aquário para um par","Cerca de 470 litros, com 1,80 m de comprimento"],
 ["Temperatura","23 a 27 °C"],
 ["pH","6,0 a 8,0, estável"],
 ["Dureza (GH)","5 a 20 dGH"],
 ["Amônia e nitrito","Sempre zero"],
 ["Nitrato","Abaixo de 40 ppm; quanto menor, melhor"],
 ["Tamanho adulto","25 a 35 cm"],
 ["Tempo de vida","10 a 15 anos; até 20 com ótimos cuidados"],
 ["Base da alimentação","Ração em grãos para ciclídeos"]) + """
<h2 id="litros">Quantos litros precisa o aquário de um oscar?</h2>
<p>O mínimo prático para um adulto é de <strong>280 litros</strong>. Para dois, pense em 470. “Aquário de 200 litros” é uma busca comum, mas esse volume só serve para a fase de crescimento. A base pesa mais do que a altura: o peixe precisa conseguir virar o corpo sem raspar no vidro, e aquário alto e estreito não resolve.</p>
<p>Meça o que você já tem com a <a href="{calc}">calculadora de litros</a> e veja na página de <a href="{oscartam}">tamanho do oscar</a> em que mês ele deixa de caber.</p>
<h2 id="filtro">Filtro, troca de água e segurança</h2>
<p>O oscar come fazendo sujeira e produz muito resíduo. Use filtragem de <strong>6 a 8 vezes o volume do aquário por hora</strong> e troque de <strong>40 a 50% da água por semana</strong>, sem cloro e na mesma temperatura. Teste o nitrato antes da troca para conhecer o número real.</p>
<ul><li><strong>Cicle antes de comprar.</strong> Um peixe desse porte em filtro novo causa pico de amônia em dias. Veja a <a href="{ciclo}">ciclagem passo a passo</a>.</li><li><strong>Proteja o aquecedor</strong> com grade: o oscar empurra e quebra equipamentos.</li><li><strong>Tampa pesada.</strong> Ele salta quando se assusta ou vai atrás de comida.</li><li><strong>Decoração firme e sem pontas.</strong> Pedras devem apoiar no vidro do fundo e não sobre a areia, porque ele cava.</li></ul>
<h2 id="comida">O que dar de comer</h2>
<p>Ração de qualidade para ciclídeos é a base. Complete com krill, camarão, minhoca e um pouco de vegetal. Filhotes comem 3 vezes por dia; adultos, uma vez por dia ou dia sim, dia não. Não use peixinho vivo como alimento: ele traz doença e nutre mal. As porções e o cardápio semanal estão em <a href="{oscarfood}">o que o peixe oscar come</a>.</p>
<h2 id="companhia">Peixes compatíveis com oscar</h2>
<p>A primeira regra é simples: o que cabe na boca vira comida. A segunda é que quase toda combinação exige perto de <strong>470 litros</strong>.</p>
""" + tb(["Companheiro","Vai bem?"],
 ["Cascudos grandes","Costumam funcionar, com abrigo próprio"],
 ["Peixe-dólar (<em>Metynnis</em>) e pacus pequenos do aquarismo","Sim, em grupo e já crescidos"],
 ["Jack Dempsey, firemouth e ciclídeos de porte parecido","Possível com espaço; observe brigas"],
 ["Tetras, guppies, camarões","Não: serão comidos"],
 ["Outro oscar","Possível em 470 litros; nem todo par se aceita"]) + """
<p>Ser grande não garante a paz. Na desova, o oscar defende o território com força, e um oscar estressado também pode apanhar. Manter <strong>um só</strong> é uma escolha perfeitamente boa: ele interage com as pessoas e não fica triste por estar sem companhia.</p>
<h2 id="comportamento">Comportamento: por que ele deita e cava</h2>
<p>O oscar aprende quem o alimenta, pede comida no vidro, muda enfeites de lugar e “emburra” depois de mudanças. Deitar de lado por um tempo após uma troca de água ou de decoração pode ser só isso. Se durar mais de alguns dias ou vier com respiração acelerada, teste a água.</p>
<h2 id="reproducao">Reprodução do oscar</h2>
<p>Pela aparência, quase não dá para distinguir macho de fêmea. O mais seguro é criar um grupo jovem e deixar que o casal se forme, o que pode levar anos. O par limpa uma superfície plana e deposita de <strong>1.000 a 3.000 ovos</strong>, que eclodem em 48 a 72 horas. Os pais cuidam das larvas, que nadam livremente em cerca de uma semana e já aceitam náuplios de artêmia. Antes de tentar, pense no destino de centenas de peixes que chegarão a 30 cm.</p>
<h2 id="custo">O peixe custa pouco; o aquário, não</h2>
<p>Filhotes comuns são baratos, e variedades como albino e véu custam mais. O gasto de verdade está no aquário grande, no móvel que suporta o peso, no filtro, na energia e na água das trocas. Só a água de um aquário de 280 litros pesa 280 kg. Feche essa conta antes de escolher entre os <a href="{oscartipos}">tipos de oscar</a>.</p>
<div class="callout callout-warn"><strong>Nunca solte um oscar em rio ou lago.</strong> Mesmo sendo uma espécie brasileira, ele não é nativo de todas as bacias do país, e peixe de aquário pode levar doenças. Se não puder mantê-lo, procure uma loja ou outro aquarista.</div>
<h2 id="alerta">Sinais de alerta</h2>
<ul><li>Buraquinhos na cabeça ou na linha lateral.</li><li>Respiração pesada ou boca na superfície.</li><li>Olhos opacos ou saltados.</li><li>Falta de apetite por vários dias.</li><li>Esfregar o corpo nas pedras.</li></ul>
<p>Comece sempre pelo teste da água. O passo seguinte está em <a href="{oscardoenca}">doenças do peixe oscar</a>.</p>
""",
 "faq": [
  ("Quantos litros precisa um peixe oscar?", "Pelo menos 280 litros para um adulto e cerca de 470 para dois. Um aquário de 200 litros só serve durante o crescimento."),
  ("Peixe oscar é bom para iniciantes?", "Como primeiro peixe, não. Ele é resistente, mas o aquário grande, o filtro forte e as trocas semanais pesam para quem está começando."),
  ("Quanto tempo vive um peixe oscar?", "De 10 a 15 anos, em geral. Com espaço e água estável, há relatos de 20 anos."),
  ("Pode ter só um peixe oscar no aquário?", "Pode, e costuma ser a opção mais tranquila. O oscar interage com as pessoas e não precisa de companhia."),
  ("Oscar e apaiari são o mesmo peixe?", "Sim. Apaiari e acará-açu são nomes brasileiros do Astronotus ocellatus, vendido nas lojas como oscar.")],
 "method": "Este guia resume o nosso material em inglês sobre oscar. Os volumes são mínimos práticos convertidos de galões e arredondados. Quando nossas páginas trazem faixas diferentes de crescimento, usamos a tabela mais recente. O conteúdo é educativo e não substitui um veterinário.",
 "refs": [MERCK],
}

TAM = {
 "path": "/guides/oscar-fish-care/size-growth/",
 "keyword": "peixe oscar tamanho máximo",
 "crumb": "Oscar: tamanho e crescimento",
 "card": "Tabela de 1 mês a 3 anos em centímetros e o aquário de cada fase.",
 "group": "oscar", "tag": TAG, "image": IMG,
 "title": "Peixe oscar: tamanho máximo e crescimento mês a mês",
 "description": "O peixe oscar chega a 25 a 35 cm no aquário. Veja a tabela de crescimento mês a mês, o peso, o aquário de cada fase e por que ele não cresce.",
 "h1": "Tamanho do peixe oscar: quanto cresce e em quanto tempo",
 "meta": ["📏 25 a 35 cm adulto", "📈 Cerca de 2,5 cm por mês no 1º ano", "🕓 Adulto com 2 a 3 anos"],
 "toc": [("maximo","Tamanho máximo"),("tabela","Crescimento por idade"),("aquario","Aquário de cada fase"),("fatores","O que faz crescer"),("nanismo","O mito do aquário"),("rapido","Crescer rápido demais"),("faq","Perguntas frequentes")],
 "body": """
<p>No aquário, o <strong>tamanho do peixe oscar</strong> adulto fica entre <strong>25 e 35 cm</strong>, com cerca de 30 cm como medida típica e peso de 0,9 a 1,6 kg. Ele cresce em torno de 2,5 cm por mês no primeiro ano e completa o tamanho entre 2 e 3 anos. O exemplar de 5 cm da loja vai precisar de um aquário grande antes do que parece.</p>
<h2 id="maximo">Qual o tamanho máximo do oscar?</h2>
""" + tb(["Medida","No aquário","Máximo citado"],
 ["Comprimento","25 a 35 cm","Cerca de 45 cm"],
 ["Peso","0,9 a 1,6 kg","Cerca de 1,6 kg"],
 ["Altura do corpo","10 a 13 cm","15 cm"]) + """
<p>O corpo conta tanto quanto o comprimento. O oscar é alto e musculoso, com altura perto de um terço do comprimento. Um oscar de 30 cm ocupa muito mais espaço do que um peixe fino da mesma medida.</p>
<h2 id="tabela">Tabela de crescimento do oscar por idade</h2>
""" + tb(["Idade","Tamanho esperado","O que está acontecendo"],
 ["1 mês","2 a 2,5 cm","Alevino, come o tempo todo"],
 ["3 meses","6 a 9 cm","Tamanho comum nas lojas"],
 ["6 meses","13 a 18 cm","Fase mais rápida; surgem as cores adultas"],
 ["9 meses","18 a 23 cm","Já deveria estar no aquário definitivo"],
 ["1 ano","23 a 28 cm","O ritmo começa a cair"],
 ["1 ano e meio","25 a 30 cm","Costuma atingir a maturidade sexual"],
 ["2 a 3 anos","28 a 35 cm","Tamanho adulto"]) + """
<p>Use a tabela como tendência e não como meta. Dois irmãos da mesma desova, com a mesma comida, podem ter 5 cm de diferença com um ano de idade. Para acompanhar, fotografe o peixe junto a uma régua colada do lado de fora do vidro, uma vez por mês.</p>
<h2 id="aquario">Que aquário ele precisa em cada fase</h2>
""" + tb(["Tamanho do oscar","Aquário mínimo","O que fazer"],
 ["5 a 10 cm","150 litros","Só para crescer; já planeje a troca"],
 ["10 a 18 cm","210 a 280 litros","Hora do aquário definitivo"],
 ["18 a 25 cm","280 litros","Reforce o filtro e as trocas"],
 ["Acima de 25 cm","280 a 470 litros","470 se houver outros peixes"]) + """
<p>Não sabe quantos litros cabem no seu? Coloque as medidas na <a href="{calc}">calculadora de litros do aquário</a> e compare com o volume útil. As demais exigências estão no guia do <a href="{oscar}">peixe oscar</a>.</p>
<h2 id="fatores">O que faz o oscar crescer bem</h2>
<ol>
<li><strong>Água limpa.</strong> É o fator de maior peso. Com nitrato sempre abaixo de 20 ppm, o peixe cresce mais do que com 60 ppm.</li>
<li><strong>Espaço.</strong> Aquário pequeno concentra resíduos, e isso freia o crescimento.</li>
<li><strong>Comida variada e proteica</strong>, com boa ração de base. Veja <a href="{oscarfood}">o que o oscar come</a>.</li>
<li><strong>Frequência.</strong> Filhote come 2 ou 3 vezes por dia, não uma.</li>
<li><strong>Temperatura.</strong> Entre 25 e 27 °C, o metabolismo funciona melhor do que a 23 °C.</li>
<li><strong>Linhagem.</strong> Oscar véu e algumas variedades muito selecionadas ficam um pouco menores.</li>
</ol>
<h2 id="nanismo">“O peixe cresce conforme o aquário”: verdade ou mito?</h2>
<p>Mito, e dos perigosos. No aquário apertado, o esqueleto desacelera, mas os órgãos continuam se desenvolvendo. O resultado é um peixe de corpo curto, cabeça grande, coluna torta e dificuldade para flutuar, com vida reduzida a 3 ou 5 anos. Mudá-lo depois para um aquário grande melhora o bem-estar, mas não desfaz o dano.</p>
<div class="callout callout-warn"><strong>Oscar de um ano com menos de 15 cm é sinal de problema.</strong> Verifique, nesta ordem: litros, nitrato, número de refeições e temperatura. Só depois considere que ele seja naturalmente pequeno.</div>
<h2 id="rapido">Como fazer o oscar crescer rápido (e por que não exagerar)</h2>
<p>Dá para acelerar com quatro refeições pesadas por dia, mas o resultado comum é um adulto gordo, curto e com fígado gorduroso. O caminho saudável é constante: ração boa, variedade, água limpa e um dia de jejum por semana. Um oscar que chega a 28 cm aos dois anos com dieta equilibrada tende a viver mais do que outro que chegou lá com 14 meses comendo só krill.</p>
""",
 "faq": [
  ("Quantos centímetros cresce um peixe oscar?", "De 25 a 35 cm em aquário, com cerca de 30 cm como medida típica. Exemplares excepcionais chegam perto de 45 cm."),
  ("Quanto tempo o oscar demora para crescer?", "Ele chega a 23 a 28 cm com um ano e ao tamanho adulto entre 2 e 3 anos."),
  ("Qual o tamanho de um oscar de 6 meses?", "De 13 a 18 cm. É a fase de crescimento mais rápido, quando o aquário de cria deixa de bastar."),
  ("Quanto pesa um peixe oscar adulto?", "De 0,9 a 1,6 kg."),
  ("Por que meu oscar não cresce?", "As causas mais comuns são aquário pequeno, nitrato acima de 40 ppm, dieta pobre, uma só refeição por dia na fase jovem ou água abaixo de 23 °C.")],
 "method": "A tabela é a versão métrica do nosso gráfico em inglês, atualizado em dezembro de 2026. São faixas observadas em criação, com grande variação individual. Os volumes foram convertidos de galões e arredondados.",
 "refs": [],
}

COMIDA = {
 "path": "/guides/oscar-fish-care/food/",
 "keyword": "o que o peixe oscar come",
 "crumb": "Oscar: alimentação",
 "card": "Cardápio semanal, quantas vezes por dia e alimentos que fazem mal.",
 "group": "oscar", "tag": TAG, "image": IMG,
 "title": "O que o peixe oscar come: ração, petiscos e cardápio semanal",
 "description": "O que o peixe oscar come e quantas vezes por dia: ração para ciclídeos, krill, minhoca, vegetais, cardápio semanal e o que evitar dar a ele.",
 "h1": "O que o peixe oscar come e quantas vezes alimentar",
 "meta": ["🍚 Ração: 70 a 80% da dieta", "⏱️ Regra dos 3 minutos", "🚫 Nada de peixinho vivo"],
 "toc": [("lista","O que ele pode comer"),("frequencia","Quantas vezes por dia"),("cardapio","Cardápio semanal"),("natureza","Na natureza"),("evitar","O que evitar"),("recusa","O oscar não quer comer"),("excesso","Sinais de excesso"),("faq","Perguntas frequentes")],
 "body": """
<p>O <strong>peixe oscar come</strong> de tudo, com preferência por proteína animal. A base deve ser uma <strong>ração em grãos para ciclídeos</strong>, que responde por 70 a 80% da dieta. O resto vem de krill, camarão, minhoca e vegetais. Filhotes comem 3 vezes por dia; adultos, <strong>uma vez por dia ou dia sim, dia não</strong>.</p>
<h2 id="lista">O que o peixe oscar pode comer</h2>
""" + tb(["Alimento","Para que serve","Frequência"],
 ["Ração grande para ciclídeos","Base da dieta","Em quase toda refeição"],
 ["Krill, mysis ou camarão congelado","Proteína e cor","2 ou 3 vezes por semana"],
 ["Minhoca de origem limpa","Excelente petisco proteico","1 ou 2 vezes por semana"],
 ["Ervilha cozida sem casca","Fibra; ajuda contra prisão de ventre","1 vez por semana"],
 ["Ração com espirulina","Parte vegetal","1 ou 2 vezes por semana"],
 ["Grilo ou tenébrio bem alimentado","Estímulo","De vez em quando"]) + """
<p>No rótulo da ração, procure farinha de peixe ou krill como primeiro ingrediente, de <strong>35 a 45% de proteína</strong> e vitamina C. Para adultos, grãos de 7 a 10 mm. Descongele os congelados e deixe os liofilizados de molho por um minuto: alimento seco que incha no intestino causa estufamento.</p>
<h2 id="frequencia">Quantas vezes por dia alimentar o oscar</h2>
""" + tb(["Tamanho","Refeições por dia","Porção"],
 ["Até 5 cm","3 ou 4","O que come em 1 a 2 minutos"],
 ["5 a 10 cm","3","O que come em 2 minutos"],
 ["10 a 20 cm","2","O que come em 2 a 3 minutos"],
 ["Acima de 20 cm","1, ou dia sim, dia não","O que come em 3 minutos"]) + """
<div class="callout"><strong>Pedir não é sentir fome.</strong> O oscar aprende que bater no vidro traz comida e vai pedir para sempre. Em qualquer idade, um dia de jejum por semana faz bem. Depois de 3 minutos, retire o que sobrou.</div>
<h2 id="cardapio">Cardápio semanal do oscar</h2>
""" + tb(["Dia","Adulto (mais de 20 cm)","Jovem (10 a 20 cm)"],
 ["Segunda","Ração","Ração de manhã e à tarde"],
 ["Terça","Krill ou mysis","Ração; krill à tarde"],
 ["Quarta","Jejum","Ração de manhã e à tarde"],
 ["Quinta","Ração","Ração; minhoca à tarde"],
 ["Sexta","Minhoca","Ração de manhã e à tarde"],
 ["Sábado","Ração e ervilha","Ração; ervilha à tarde"],
 ["Domingo","Ração com espirulina","Ração; espirulina à tarde"]) + """
<h2 id="natureza">O que o apaiari come na natureza</h2>
<p>Na Amazônia, ele se alimenta de insetos, larvas, crustáceos, caramujos e peixes pequenos, além de frutos e sementes que caem na mata alagada. Daí saem duas lições: a proteína é a base, mas a parte vegetal também conta. Dieta só de carne favorece fígado gorduroso.</p>
<h2 id="evitar">O que não dar ao oscar</h2>
<ul>
<li><strong>Kinguio e outros peixinhos vivos.</strong> Kinguios contêm tiaminase, enzima que destrói a vitamina B1, são gordurosos e chegam de tanques lotados, com <a href="{ictio}">íctio</a>, columnariose e vermes.</li>
<li><strong>Coração de boi, frango e outras carnes de mamífero ou ave.</strong> O oscar não processa bem essa gordura.</li>
<li><strong>Pão e biscoito.</strong> Não nutrem e sujam a água.</li>
<li><strong>Ração aberta há mais de 6 meses.</strong> A vitamina C se perde, e a deficiência contribui para o <a href="{oscardoenca}">buraco na cabeça</a>.</li>
</ul>
<p>Quer dar alimento vivo como estímulo? Minhocas limpas e grilos bem alimentados são mais seguros.</p>
<h2 id="recusa">Meu oscar não quer comer: o que fazer</h2>
<p>Um adulto saudável aguenta uma semana sem comida, então uma refeição recusada não é emergência. Verifique nesta ordem:</p>
<ol><li>Amônia, nitrito e nitrato.</li><li>Temperatura: abaixo de 23 °C, o apetite cai.</li><li>Mudanças recentes de aquário, decoração, companheiro ou ração. Ele costuma voltar em poucos dias.</li><li>O corpo: buracos na cabeça, pontos brancos, fezes brancas em fio, barriga inchada ou respiração pesada indicam doença.</li></ol>
<h2 id="excesso">Sinais de que você está dando comida demais</h2>
<ul><li>Nitrato acima de 40 ppm entre uma troca e outra.</li><li>Grãos no fundo uma hora depois.</li><li>Barriga sempre redonda.</li><li><a href="{turva}">Água turva</a> e película na superfície.</li><li>Peixe grosso e curto em vez de comprido: compare com a <a href="{oscartam}">tabela de tamanho</a>.</li></ul>
""",
 "faq": [
  ("Quantas vezes por dia o peixe oscar come?", "Filhotes de 5 a 10 cm, 3 vezes. De 10 a 20 cm, 2 vezes. Adultos acima de 20 cm, uma vez por dia ou dia sim, dia não."),
  ("Quantos dias o peixe oscar fica sem comer?", "Um adulto saudável passa de uma a duas semanas sem dano. Filhotes não devem ficar mais de dois dias."),
  ("O peixe oscar pode comer carne?", "Evite carne de boi e de frango. Prefira krill, camarão, minhoca e ração para ciclídeos."),
  ("O peixe oscar come outros peixes?", "Sim, qualquer peixe que caiba na boca. Por isso não deve viver com espécies pequenas."),
  ("Por que o oscar cospe a ração?", "Em geral, o grão está grande ou duro, e ele o amolece. Se durar dias e vier com outros sinais, teste a água.")],
 "method": "Porções, frequências e cardápio vêm do nosso guia em inglês e refletem a prática de criação. Os tamanhos foram convertidos para centímetros. Ajuste pela condição do peixe e pelos testes da água.",
 "refs": [],
}

TIPOS = {
 "path": "/guides/oscar-fish-care/types/",
 "keyword": "tipos de oscar peixe",
 "crumb": "Tipos de oscar",
 "card": "Tigre, vermelho, albino, lutino, véu e os azuis tingidos que você deve evitar.",
 "group": "oscar", "tag": TAG, "image": IMG,
 "title": "Tipos de oscar: tigre, albino, vermelho, véu e outros",
 "description": "Conheça os tipos de peixe oscar: tigre, vermelho, albino, lutino, limão, preto e véu. Veja por que mudam de cor e por que o azul é tingido.",
 "h1": "Tipos de peixe oscar: cores, nadadeiras e como reconhecer",
 "meta": ["🎨 Uma só espécie", "🐯 O tigre é o mais comum", "⚠️ Azul é tingido"],
 "toc": [("tabela","Tabela de tipos"),("tigre","Oscar tigre"),("vermelho","Oscar vermelho"),("albino","Albino e lutino"),("veu","Oscar véu"),("azul","Oscar azul"),("cor","Mudança de cor"),("loja","Como escolher"),("faq","Perguntas frequentes")],
 "body": """
<p>Todos os <strong>tipos de oscar</strong> do aquarismo são a mesma espécie, <em>Astronotus ocellatus</em>. Tigre, vermelho, albino, limão e véu são variedades de cor ou de nadadeira criadas por seleção. O tamanho final, o aquário e os cuidados são praticamente os mesmos. A escolha é estética, com uma exceção importante: os azuis e roxos são tingidos.</p>
<h2 id="tabela">Tabela dos tipos de oscar</h2>
""" + tb(["Tipo","Aparência","Observação"],
 ["<strong>Selvagem</strong> (apaiari)","Verde-oliva escuro, faixas claras e ocelo com anel laranja na cauda","Forma original; o filhote é bem diferente do adulto"],
 ["<strong>Tigre</strong>","Fundo preto com manchas laranja e vermelhas","O mais vendido"],
 ["<strong>Vermelho</strong>","Grandes áreas vermelho-alaranjadas","A cor depende em parte da dieta"],
 ["<strong>Albino</strong>","Branco ou creme, manchas laranja, olhos rosados ou vermelhos","Não produz melanina"],
 ["<strong>Lutino</strong>","Parecido com o albino, de olhos escuros","Muitas vezes vendido como albino"],
 ["<strong>Branco</strong>","Quase todo branco, marcas apagadas","Selecionado de linhagem albina"],
 ["<strong>Limão</strong>","Amarelo-claro","Variação suave da linha albina"],
 ["<strong>Preto</strong>","Base quase preta, pouco laranja","Em geral, um tigre escuro"],
 ["<strong>Véu</strong>","Nadadeiras longas em qualquer cor","Mais lento; a nadadeira rasga fácil"],
 ["<strong>Azul, roxo ou verde</strong>","Cor artificial","Tingido: não compre"]) + """
<h2 id="tigre">Oscar tigre</h2>
<p>É a imagem clássica do oscar: corpo escuro cortado por manchas laranja irregulares e o ocelo perto da cauda. Não há dois iguais. Na loja, com 7 ou 8 cm, ele pode parecer apenas barrento. O desenho adulto se define entre <strong>4 e 8 meses</strong>.</p>
<h2 id="vermelho">Oscar vermelho</h2>
<p>Nasceu da seleção do tigre e troca o marmorizado por blocos de cor. Ração com astaxantina e krill mantém o vermelho mais intenso. Esse é o único efeito real dos alimentos “que realçam a cor”: reforçam tons vermelhos e laranja, e nada mais. Veja a dieta completa em <a href="{oscarfood}">o que o oscar come</a>.</p>
<h2 id="albino">Oscar albino ou lutino?</h2>
<p>Olhe os olhos. No <strong>albino</strong>, são rosados ou vermelhos, porque falta melanina no corpo todo. No <strong>lutino</strong>, são escuros. As lojas confundem os dois com frequência.</p>
<p>O albino verdadeiro é sensível à luz. Use iluminação moderada e ofereça sombra sob troncos ou pedras. Com isso, ele fica tão ativo quanto os outros. Nomes como “albino tiger” e “albino red” indicam apenas se as manchas laranja são marmorizadas ou em blocos.</p>
<h2 id="veu">Oscar véu</h2>
<p>As nadadeiras longas chamam a atenção e cobram um preço: ele nada devagar, perde a disputa por comida, rasga a cauda em decoração pontuda e tem mais <a href="{oscardoenca}">podridão de nadadeira</a>. O corpo costuma ficar alguns centímetros menor. Mantenha-o sozinho ou com um companheiro grande e calmo.</p>
<h2 id="azul">Existe oscar azul?</h2>
<p>Não. Peixes vendidos como azul, roxo, “blueberry” ou “painted” foram mergulhados ou injetados com corante. O processo remove o muco protetor, causa dor e mata muitos em poucos meses. Nos que sobrevivem, a cor some em cerca de um ano.</p>
<div class="callout callout-warn"><strong>Não compre oscar tingido.</strong> A prática só continua porque vende. Muitas fotos de “oscar azul” na internet são editadas ou mostram outra espécie.</div>
<h2 id="cor">Por que o oscar muda de cor</h2>
""" + tb(["O que você vê","O que costuma ser"],
 ["Filhote com ondas brancas que vira outro peixe","Normal; termina por volta dos 6 meses"],
 ["Escurece em segundos","Exibição, irritação ou desova"],
 ["Fica pálido após uma mudança","Estresse; volta em alguns dias"],
 ["Perde a cor ao longo de semanas","Nitrato alto, dieta pobre ou doença"],
 ["Albino com manchas escuras novas","Observe: pode ser pigmento, cicatriz ou irritação. Teste a água"]) + """
<h2 id="loja">Como escolher um oscar na loja</h2>
<ul><li>Olhos limpos, sem inchaço.</li><li>Pele lisa acima dos olhos, sem furinhos.</li><li>Nadadeiras abertas e inteiras.</li><li>Curiosidade: filhote escondido no fundo é mau sinal.</li><li>Barriga cheia, nem funda nem estufada.</li></ul>
<p>Qualquer que seja a cor, ele vai chegar a cerca de 30 cm. Confira a <a href="{oscartam}">tabela de crescimento</a> e os <a href="{oscar}">cuidados com o oscar</a> antes de levar.</p>
""",
 "faq": [
  ("Quantos tipos de oscar existem?", "Os mais conhecidos são selvagem, tigre, vermelho, albino, lutino, branco, limão, preto e véu. Todos são Astronotus ocellatus."),
  ("Qual a diferença entre oscar albino e lutino?", "O albino não tem melanina, e seus olhos são rosados ou vermelhos. O lutino tem corpo parecido, mas olhos escuros."),
  ("Oscar albino cresce quanto?", "O mesmo que os demais: de 25 a 35 cm em aquário, com cerca de 30 cm como medida típica."),
  ("Oscar bronze é um tipo de oscar?", "É um nome comercial para peixes de tom marrom ou dourado. Não encontramos uma definição padronizada, então avalie o peixe e não o rótulo."),
  ("Oscar azul é natural?", "Não. A cor vem de corante, aplicado por injeção ou banho, e costuma encurtar a vida do peixe.")],
 "method": "A classificação vem do nosso guia em inglês e descreve variedades comerciais, não subespécies. Nomes de loja mudam de região para região; quando não há definição padronizada, dizemos isso.",
 "refs": [],
}

DOENCA = {
 "path": "/guides/oscar-fish-care/diseases/",
 "keyword": "peixe oscar doenças",
 "crumb": "Oscar: doenças",
 "card": "Tabela de sintomas, buraco na cabeça, parasitas e o que fazer primeiro.",
 "group": "oscar", "tag": "🩺 Oscar (apaiari)", "image": IMG,
 "title": "Doenças do peixe oscar: sintomas e o que fazer primeiro",
 "description": "Doenças do peixe oscar pelos sintomas: buraco na cabeça, íctio, podridão de nadadeira, olho saltado e parasitas. Veja o que fazer primeiro.",
 "h1": "Doenças do peixe oscar: identifique pelos sintomas",
 "meta": ["🧪 Teste a água primeiro", "🔎 Tabela de sintomas", "🏥 Aquário hospital"],
 "toc": [("primeiro","O que fazer primeiro"),("sintomas","Tabela de sintomas"),("buraco","Buraco na cabeça"),("bacterias","Nadadeiras, olhos e inchaço"),("ictio","Íctio"),("parasitas","Parasitas"),("hospital","Aquário hospital"),("prevencao","Prevenção"),("faq","Perguntas frequentes")],
 "body": """
<p>A maioria das <strong>doenças do peixe oscar</strong> começa na água. Ele é resistente, mas suja muito. Quando o nitrato sobe ou o filtro não dá conta, a imunidade cai e germes que já estavam ali aproveitam. Por isso, <strong>teste a água antes de medicar</strong>.</p>
<div class="callout callout-warn"><strong>Procure um veterinário que atenda peixes</strong> se o oscar piorar em horas, estiver ofegante, com escamas eriçadas ou com feridas que aumentam. Esta página ajuda a observar e a agir, mas não dá diagnóstico.</div>
<h2 id="primeiro">O que fazer primeiro</h2>
<ol>
<li>Meça amônia, nitrito, nitrato, pH e temperatura. Anote.</li>
<li><strong>Amônia ou nitrito acima de zero:</strong> troque 50% da água sem cloro, suspenda a comida e repita todo dia. Não medique ainda: a causa provável está aí.</li>
<li><strong>Nitrato acima de 40 ppm:</strong> reduza com várias trocas ao longo de dias e não com uma só, enorme.</li>
<li>Confira se a temperatura está entre 25 e 27 °C e se o aquecedor funciona.</li>
<li>Com boa luz, observe pele, cabeça, nadadeiras, olhos, respiração e fezes.</li>
<li>Se precisar tratar, isole o peixe e use <strong>um remédio por vez</strong>, até o fim.</li>
</ol>
<h2 id="sintomas">Tabela de sintomas do oscar</h2>
""" + tb(["O que você vê","Causa mais provável"],
 ["Pontos brancos como grãos de sal","Íctio"],
 ["Furos acima dos olhos ou na linha lateral","Buraco na cabeça (HITH/HLLE)"],
 ["Nadadeira desfiada, com borda branca","Podridão de nadadeira"],
 ["Não come, fica no fundo ou escondido","Água ruim, estresse ou parasita interno"],
 ["Barriga inchada com escamas eriçadas","Hidropisia"],
 ["Nada de lado ou de cabeça para baixo","Problema na bexiga natatória"],
 ["Ofegante na superfície","Pouco oxigênio, amônia ou vermes nas brânquias"],
 ["Um olho saltado","Pancada, na maioria das vezes"],
 ["Os dois olhos saltados","Infecção interna ou água ruim"],
 ["Fezes brancas em fio e emagrecimento","Parasitas internos"],
 ["Manchas branco-acinzentadas que avançam rápido","Columnariose"],
 ["Esfrega o corpo na decoração","Íctio, vermes de pele ou amônia"]) + """
<h2 id="buraco">Oscar com buraco na cabeça</h2>
<p>É a doença mais associada ao oscar. Começa com furinhos acima dos olhos e pode virar crateras na cabeça e na linha lateral. Os fatores mais ligados a ela são <strong>nitrato alto por muito tempo, dieta pobre e água velha</strong>. O protozoário <em>Hexamita</em> aparece com frequência como fator secundário.</p>
<ul><li>Faça trocas frequentes até manter o nitrato abaixo de 20 ppm.</li><li>Troque a ração velha por uma nova, com vitamina C, e varie a dieta. Veja <a href="{oscarfood}">o que o oscar come</a>.</li><li>Verifique se o aquário tem <a href="{oscar}">pelo menos 280 litros</a>.</li><li>Com fezes brancas e perda de peso, peça orientação veterinária sobre metronidazol.</li></ul>
<p>Furos pequenos param de avançar e podem fechar com água boa. Os grandes deixam cicatriz.</p>
<h2 id="bacterias">Nadadeiras, olhos e inchaço</h2>
<p><strong>Podridão de nadadeira.</strong> É bacteriana e quase sempre vem depois de água ruim ou mordida. Casos leves melhoram em até duas semanas só com água limpa. Se a erosão alcançar a base da nadadeira, é caso de antibacteriano com orientação.</p>
<p><strong>Columnariose.</strong> Parece algodão ou fungo, mas é bactéria e pode matar em 48 horas. Não aumente a temperatura: ela avança mais rápido no calor. É uma das poucas situações em que esperar é um erro.</p>
<p><strong>Olho opaco.</strong> Em um olho só, depois de mexer na decoração, costuma ser raspão e some com água limpa. Nos dois, suspeite da água.</p>
<p><strong>Hidropisia.</strong> Barriga inchada e escamas abertas como pinha são sinais de falência de órgãos e não uma doença única. O prognóstico é ruim, e o atendimento precisa ser rápido.</p>
<h2 id="ictio">Íctio no oscar</h2>
<p>Costuma surgir depois de uma troca com água fria ou da chegada de um peixe sem quarentena. Os pontos são pequenos e iguais, como sal. O remédio só atinge o parasita quando ele está solto na água, então o tratamento é repetido por dias. Siga o <a href="{ictio}">cronograma de tratamento do íctio</a> e calcule a dose pelos <a href="{calc}">litros reais</a>.</p>
<h2 id="parasitas">Parasitas do oscar</h2>
""" + tb(["Parasita","Sinais","Princípio ativo usado"],
 ["Vermes das brânquias e da pele","Respiração rápida, muco, peixe se esfregando","Praziquantel"],
 ["<em>Hexamita</em> / <em>Spironucleus</em>","Fezes brancas em fio, magreza","Metronidazol"],
 ["<em>Camallanus</em>","Fios vermelhos saindo do ânus","Levamisol ou fembendazol, repetido em 3 semanas"],
 ["Verme-âncora e piolho-de-peixe","Parasita visível preso à pele","Remoção e antiparasitário"],
 ["Oodinium (veludo)","Pó dourado e nadadeiras fechadas","Cobre ou produto específico"]) + """
<p>A tabela informa qual substância costuma ser usada, sem dose. Confirme o parasita e a dosagem com um veterinário: excesso de cobre ou de vermífugo também mata.</p>
<h2 id="hospital">Como montar um aquário hospital</h2>
<ul><li>De 80 a 150 litros, fundo sem areia, aquecedor e filtro de espuma.</li><li>Deixe essa espuma funcionando no aquário principal para que já esteja ciclada.</li><li>Retire o carvão ativado durante o tratamento.</li><li>Coloque um tubo de PVC largo como abrigo e reduza a luz.</li><li>Troque 25% por dia e reponha só a parte do remédio que saiu.</li></ul>
<h2 id="prevencao">Prevenção que funciona</h2>
<ul><li>Troca semanal de 40 a 50% da água, na mesma temperatura.</li><li>Nitrato abaixo de 20 ppm.</li><li>Quarentena de 4 semanas para todo peixe novo.</li><li>Nada de peixinho vivo como comida.</li><li>Ração nova a cada 6 meses.</li></ul>
""",
 "faq": [
  ("Quais são as doenças mais comuns do peixe oscar?", "Íctio, buraco na cabeça, podridão de nadadeira, columnariose, olho saltado, olho opaco e hidropisia. Quase todas se aproveitam de água ruim."),
  ("Como curar buraco na cabeça do oscar?", "Corrija primeiro a água, com nitrato abaixo de 20 ppm, e melhore a dieta. Se houver fezes brancas e emagrecimento, consulte um veterinário, porque pode haver Hexamita."),
  ("Por que meu oscar fica deitado no fundo?", "Pode ser só reação a uma mudança, e passa em poucos dias. Se houver respiração acelerada, falta de apetite ou manchas, teste a água na hora."),
  ("Posso usar sal no aquário do oscar?", "Só com objetivo e prazo definidos, como apoio na recuperação de nadadeiras. Sal permanente não previne doenças."),
  ("Por que meu oscar vive doente?", "Doença que volta costuma indicar nitrato alto entre as trocas, filtro fraco ou temperatura instável. Corrija a rotina antes de tratar cada sintoma.")],
 "method": "A tabela de sintomas vem do nosso guia em inglês. Retiramos as doses de antibióticos e vermífugos porque dependem do produto, do peso e do diagnóstico. Sintomas parecidos têm causas diferentes, e a confirmação cabe a um veterinário.",
 "refs": [MERCK],
}
PAGES = [OSCAR, TAM, COMIDA, TIPOS, DOENCA]
