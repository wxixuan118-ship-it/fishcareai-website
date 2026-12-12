"""pt-BR guides, batch 2 (2026-12-12): clownfish, koi, goldfish, betta types.
Facts come from the English page of the same path; wording, order and questions
follow what Brazilians type (Google BR autocomplete, 2026-12-12)."""

def tb(head, *rows):
    return (f'<div class="table-wrap"><table class="ptbl{" wrap" if len(head) < 4 else ""}"><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>")

CALC = "/pt-br/tools/aquarium-size-calculator/"
CICLO = "/pt-br/guides/how-to-cycle-a-fish-tank/"
ICTIO = "/pt-br/guides/ich-treatment/"
TURVA = "/pt-br/guides/cloudy-aquarium-water/"
BETTA = "/pt-br/guides/betta-fish-care/tank-mates/"
TIPOSB = "/pt-br/guides/betta-fish-care/types/"
KINGUIO = "/pt-br/guides/goldfish-care/"
TIPOSK = "/pt-br/guides/goldfish-care/types/"
KOIFOOD = "/pt-br/guides/koi-fish-care/feeding/"
KOILIFE = "/pt-br/guides/koi-fish-care/lifespan/"

PALHACO = {
 "path": "/guides/clownfish-care-guide/",
 "keyword": "como criar peixe palhaço em aquário",
 "crumb": "Peixe-palhaço: cuidados",
 "card": "Litros, salinidade, alimentação, anêmona e espécies para o primeiro aquário marinho.",
 "group": "marinho",
 "tag": "🤡 Aquário marinho",
 "title": "Peixe-palhaço: como criar em aquário, litros e cuidados",
 "description": "Como criar peixe-palhaço em aquário marinho: a partir de 110 litros, 23 a 27 °C, salinidade, alimentação, espécies e se ele precisa de anêmona.",
 "h1": "Peixe-palhaço no aquário: como criar e quais cuidados ele exige",
 "meta": ["🌊 Só água salgada", "📏 A partir de 110 litros", "⏳ 10 a 15 anos ou mais"],
 "image": "/assets/guides/clownfish/ocellaris-clownfish-cc-by-3.jpg",
 "toc": [("resumo","Resumo dos cuidados"),("agua-doce","Água doce ou salgada?"),("litros","Quantos litros"),("montagem","Como montar o aquário"),("parametros","Parâmetros da água"),("comida","O que ele come"),("anemona","Precisa de anêmona?"),("especies","Espécies e tamanhos"),("companheiros","Companheiros"),("comportamento","Casal e troca de sexo"),("compra","Como escolher")],
 "body": """
<p>O <strong>peixe-palhaço</strong> é um dos peixes marinhos mais acessíveis para quem está começando, desde que a palavra “marinho” seja levada a sério. Ele precisa de água salgada, de um aquário já ciclado e de salinidade estável. O ponto de partida seguro é um <em>Amphiprion ocellaris</em> ou <em>Amphiprion percula</em> nascido em cativeiro, em um aquário de <strong>110 litros ou mais</strong>. A anêmona é opcional.</p>
<h2 id="resumo">Resumo dos cuidados com o peixe-palhaço</h2>
""" + tb(["Item","Referência"],
 ["Nível","Iniciante a intermediário em aquário marinho"],
 ["Tamanho adulto","De 7 a 17 cm, conforme a espécie"],
 ["Tempo de vida","Muitos passam de 10 a 15 anos; há registros acima de 20"],
 ["Aquário","Cerca de 110 litros para as espécies pequenas; mais para as territoriais"],
 ["Temperatura","23 a 27 °C"],
 ["Densidade","1,020 a 1,025"],
 ["Alimentação","Onívoro: ração marinha e alimentos congelados"],
 ["Temperamento","Semiagressivo, mais ainda em época de desova"]) + """
<h2 id="agua-doce">Peixe-palhaço vive em água doce?</h2>
<p>Não. Nenhuma espécie de peixe-palhaço sobrevive em água doce, nem com adaptação lenta. Quando alguém anuncia “peixe-palhaço de água doce”, trata-se de outro peixe com cores parecidas: peça o nome científico antes de comprar. O palhaço verdadeiro pertence ao gênero <em>Amphiprion</em>.</p>
<h2 id="litros">Quantos litros para um peixe-palhaço?</h2>
<p>Para um ocellaris, um percula ou um casal formado, comece com <strong>110 litros</strong>. Existem recomendações menores, mas aquário marinho pequeno muda de salinidade e temperatura muito depressa, e é essa oscilação que derruba o iniciante. Espécies maiores, como o tomate, o clarkii e o maroon, pedem de 150 a 210 litros ou mais.</p>
<p>O número do anúncio costuma ser o volume bruto. Desconte rochas, areia e a borda sem água na <a href="{calc}">calculadora de litros do aquário</a>: é o volume útil que determina quanto sal usar e quantos peixes cabem.</p>
<h2 id="montagem">Como montar o aquário do peixe-palhaço</h2>
<ol>
<li><strong>Monte e firme as rochas</strong> antes de colocar qualquer animal. Deixe tocas e barreiras visuais sem bloquear a circulação.</li>
<li><strong>Instale o básico:</strong> aquecedor, termômetro, filtragem para água salgada, bomba de circulação, tampa, testes e refratômetro. O skimmer ajuda a retirar matéria orgânica, mas não substitui a troca de água.</li>
<li><strong>Prepare a água salgada fora do aquário</strong> e confira a densidade com o refratômetro calibrado.</li>
<li><strong>Faça a ciclagem completa.</strong> Amônia e nitrito precisam chegar a zero no teste; o número de dias sozinho não prova nada. O princípio é o mesmo da <a href="{ciclo}">ciclagem do aquário de água doce</a>, com sal e bactérias próprias para marinho.</li>
<li><strong>Só então coloque o peixe</strong>, de preferência depois de um período de quarentena.</li>
</ol>
<div class="callout callout-warn"><strong>O sal não evapora.</strong> Quando o nível baixa por evaporação, complete com água doce purificada. Se você repuser com água salgada, a salinidade sobe a cada dia. Água salgada nova só entra para substituir a que saiu em uma troca parcial.</div>
<h2 id="parametros">Parâmetros da água</h2>
""" + tb(["Parâmetro","Alvo inicial","Por que importa"],
 ["Temperatura","23 a 27 °C","Evite variação rápida no mesmo dia"],
 ["Densidade","1,020 a 1,025","Meça com refratômetro calibrado"],
 ["pH","8,0 a 8,4","Depende da alcalinidade estável"],
 ["Amônia","0 ppm","Qualquer leitura pede ação"],
 ["Nitrito","0 ppm","Acima de zero, a filtragem biológica está incompleta"],
 ["Nitrato","Baixo e sob controle","O limite muda se houver corais"]) + """
<h2 id="comida">O que o peixe-palhaço come?</h2>
<p>Ele é onívoro. Na natureza, come zooplâncton, pequenos crustáceos e algas. No aquário, use uma ração marinha completa como base e varie com mysis, artêmia e misturas congeladas para peixes marinhos. Ofereça porções pequenas, <strong>uma ou duas vezes por dia</strong>, e retire o que sobrar. Descongele antes de servir e descarte o líquido do pacote. Só artêmia não é dieta completa.</p>
<h2 id="anemona">Peixe-palhaço precisa de anêmona?</h2>
<p>Não. Ele vive bem e até se reproduz sem anêmona. Na natureza, os dois se ajudam: os tentáculos urticantes protegem o peixe, que em troca leva nutrientes e movimenta a água. No aquário, a anêmona é um animal mais exigente que o próprio palhaço: pede sistema maduro, iluminação forte, fluxo controlado e proteção nas entradas das bombas. Ela pode andar pelo aquário e queimar outros animais, e o palhaço pode simplesmente ignorá-la.</p>
<h2 id="especies">Espécies de peixe-palhaço e tamanho adulto</h2>
""" + tb(["Espécie","Tamanho","Comportamento"],
 ["Ocellaris (o “Nemo” das lojas)","8 a 10 cm","O mais indicado para começar"],
 ["Percula","8 a 10 cm","Cuidados iguais aos do ocellaris; bordas pretas mais marcadas"],
 ["Skunk rosa","Cerca de 10 cm","Menos agressivo, mas ainda territorial"],
 ["Tomate","Cerca de 13 cm","Fica mais bravo ao amadurecer"],
 ["Clarkii","13 a 15 cm","Ativo e territorial"],
 ["Maroon","Até 15 a 18 cm","Grande, forte e o menos indicado para iniciantes"]) + """
<p>Nomes como Snowflake, Picasso e Storm descrevem padrões de cor selecionados, não espécies. Confirme a espécie por trás do nome antes de definir os litros.</p>
<h2 id="companheiros">Com quais peixes o palhaço convive?</h2>
<p>Gobies, blênios, peixes-cardeal e outros marinhos pacíficos de porte parecido costumam dar certo em um aquário espaçoso. Evite misturar espécies diferentes de palhaço: o que chegou primeiro tende a atacar o novo. Dois adultos que não formam casal também podem brigar sério. Tenha uma divisória ou um aquário ciclado de reserva.</p>
<h2 id="comportamento">Casal, hierarquia e troca de sexo</h2>
<p>Todo peixe-palhaço amadurece primeiro como macho. Em um grupo, o maior e dominante vira fêmea, e o segundo da fila é o macho reprodutor. Se a fêmea morre, esse macho se transforma em fêmea, sem volta. Por isso, a forma mais segura de ter um casal é comprar um par já formado ou dois juvenis de tamanhos diferentes.</p>
<p>O casal limpa uma superfície dura, a fêmea deposita os ovos e o macho cuida deles. Obter a desova é bem mais fácil do que criar as larvas, que exigem aquário próprio e rotíferos vivos.</p>
<h2 id="compra">Como escolher um peixe-palhaço saudável</h2>
<ul><li>Prefira nascidos em cativeiro: já aceitam ração e não são retirados do mar.</li><li>Peça para ver o peixe comer na loja.</li><li>Procure olhos limpos, nadadeiras inteiras e respiração calma.</li><li>Recuse peixes com muco espesso, pontos brancos, respiração acelerada ou que se esfregam nas rochas.</li></ul>
<p>O peixe é a parte barata. O orçamento real inclui aquário, rochas, sal, refratômetro, testes e a água das trocas. Respiração rápida e muco espesso podem indicar infecção por <em>Brooklynella</em>, parasita muito associado aos palhaços. Teste a água primeiro e não medique o aquário principal por palpite.</p>
""",
 "faq": [
  ("Peixe-palhaço pode viver em aquário pequeno?", "Só se “pequeno” significar perto de 110 litros. Em volumes menores, a evaporação altera a salinidade rapidamente, e sobra pouco espaço para o território do peixe."),
  ("Pode ter um peixe-palhaço sozinho?", "Pode. Ele vive bem sem par. Um casal formado também funciona, mas juntar dois adultos ao acaso costuma acabar em briga."),
  ("Quantos peixes-palhaço posso ter juntos?", "Na maioria dos aquários domésticos, um peixe ou um casal. Grupos maiores exigem muito espaço e experiência para controlar a hierarquia."),
  ("Por que meu peixe-palhaço fica em um canto só?", "Muitas vezes ele escolheu aquele canto como território, o que é comum quando não há anêmona. Confira a respiração, o apetite e se outro peixe o persegue antes de considerar normal."),
  ("Peixe-palhaço precisa de coral?", "Não. Ele precisa de água marinha estável e de um território seguro. Corais e anêmonas trazem exigências próprias de luz e água.")],
 "method": "Partimos do nosso guia em inglês, revisado com uma ficha de cuidados assinada por veterinária e materiais de instituições de conservação marinha. Quando as fontes divergem sobre o volume mínimo, adotamos o valor mais cauteloso. O texto em português foi reescrito para o leitor brasileiro e não substitui um veterinário.",
 "refs": [("PetMD: ficha de cuidados do peixe-palhaço (em inglês)","https://www.petmd.com/fish/clownfish-care-sheet"),("Great Barrier Reef Foundation: peixe-palhaço (em inglês)","https://www.barrierreef.org/the-reef/animals/clownfish"),("SEA LIFE Birmingham: biologia e longevidade (em inglês)","https://www.visitsealife.com/birmingham/information/news/clownfish/")],
}
PALHACO["body"] = PALHACO["body"].replace("{calc}", CALC).replace("{ciclo}", CICLO)

KOI_COMIDA = {
 "path": "/guides/koi-fish-care/feeding/",
 "keyword": "ração para carpa koi",
 "crumb": "Carpa koi: alimentação",
 "card": "Tabela por temperatura: quantas vezes alimentar, qual ração usar e quando parar.",
 "group": "lago",
 "tag": "🎏 Carpa koi",
 "title": "Alimentação da carpa koi: qual ração e quantas vezes por dia",
 "description": "Quantas vezes alimentar a carpa koi conforme a temperatura da água, qual ração escolher, quanta comida dar e o que fazer quando ela não come.",
 "h1": "Carpa koi: qual ração dar e quantas vezes alimentar",
 "meta": ["🌡️ A água decide, não o relógio", "⏱️ O que comem em 5 minutos", "🛑 Abaixo de 10 °C, nada"],
 "image": "/assets/encyclopedia/real/koi-fish-wikimedia-real.jpg",
 "toc": [("quantas","Quantas vezes por dia"),("racao","Como escolher a ração"),("quanto","Quanto dar"),("estacoes","Ao longo do ano"),("outros","Outros alimentos"),("nao-come","A carpa não come"),("faq","Perguntas frequentes")],
 "body": """
<p>A <strong>alimentação da carpa koi</strong> depende da temperatura da água. Acima de 18 °C, ofereça comida <strong>de 2 a 4 vezes por dia</strong>. Entre 15 e 18 °C, uma vez. Entre 10 e 15 °C, a cada 2 ou 3 dias. Abaixo de 10 °C, não alimente. Em cada refeição, dê apenas o que elas comem em cerca de 5 minutos.</p>
<h2 id="quantas">Quantas vezes alimentar a carpa koi: tabela por temperatura</h2>
<p>Use um termômetro dentro do lago, à meia profundidade. A temperatura do ar engana.</p>
""" + tb(["Água","Frequência","Tipo de ração"],
 ["Abaixo de 10 °C","Não alimentar","Nenhuma"],
 ["10 a 15 °C","A cada 2 ou 3 dias, pouco","Gérmen de trigo"],
 ["15 a 18 °C","1 vez por dia","Gérmen de trigo ou ração com menos proteína"],
 ["18 a 24 °C","2 a 4 vezes por dia","Crescimento ou cor, 32 a 40% de proteína"],
 ["24 a 28 °C","2 a 3 vezes por dia","Ração normal; vigie o oxigênio"],
 ["Acima de 28 °C","1 vez ou nenhuma","Reduza enquanto o oxigênio estiver baixo"]) + """
<div class="callout callout-warn"><strong>Por que parar a 10 °C?</strong> A carpa não tem temperatura própria: a digestão acompanha a da água. No frio, o intestino quase para e a comida fica retida. Suspenda quando a água passar vários dias abaixo de 10 °C e só volte quando ela se firmar acima disso.</div>
<h2 id="racao">Melhor ração para carpa koi: o que ler no rótulo</h2>
<ul>
<li><strong>Proteína de 32 a 40%:</strong> crescimento, para meses quentes e carpas com menos de 3 anos.</li>
<li><strong>Proteína de 25 a 32%:</strong> manutenção de adultos.</li>
<li><strong>Base de gérmen de trigo, menos de 30% de proteína:</strong> para água fresca, porque é mais fácil de digerir.</li>
<li><strong>Primeiro ingrediente:</strong> farinha de peixe é melhor sinal do que farelo de cereal.</li>
<li><strong>Tamanho do grão:</strong> cerca de 3 mm para carpas de até 15 cm e de 5 a 7 mm para adultas. Em lago com tamanhos variados, misture os grãos.</li>
<li><strong>Data:</strong> compre embalagens que durem pouco. Depois de uns 6 meses, a ração perde vitamina C e sabor. Guarde fechada, em local fresco e escuro.</li>
</ul>
<p>Prefira a ração que flutua: ela traz os peixes à superfície e permite notar quem deixou de comer. A que afunda serve melhor em dias frios, com vento ou para carpas idosas. Rações com espirulina e astaxantina reforçam vermelhos e laranjas, mas em excesso podem amarelar o branco.</p>
<h2 id="quanto">Quanta comida dar</h2>
<p>A regra dos 5 minutos resolve o dia a dia: sobrou, retire e diminua a próxima porção. Para ser mais preciso, calcule pelo peso total dos peixes: cerca de <strong>1% ao dia a 16 °C</strong>, subindo até <strong>3% a 24 °C</strong>, dividido entre as refeições.</p>
<p>Exemplo: dez carpas de 500 g somam 5 kg. A 24 °C, 3% são 150 g por dia, ou três porções de 50 g. Trate o resultado como teto e ajuste pelo que elas realmente comem.</p>
<p>O excesso prejudica primeiro a água. Sobras e fezes elevam a amônia e consomem oxigênio, e é isso que mata peixes em lagos bem alimentados. Lago novo merece ainda mais cuidado: veja como funciona a <a href="{ciclo}">ciclagem</a> e por que a <a href="{turva}">água fica turva</a> depois de comida demais.</p>
<h2 id="estacoes">A alimentação ao longo do ano</h2>
""" + tb(["Fase","O que fazer"],
 ["Água esfriando, de 20 para 15 °C","Reduza para 1 ou 2 vezes por dia e passe ao gérmen de trigo abaixo de 16 °C"],
 ["Frio, de 15 para 10 °C","Pequenas porções a cada 2 ou 3 dias"],
 ["Abaixo de 10 °C","Suspenda. As carpas usam as reservas do corpo"],
 ["Água voltando a subir","Recomece com pouco gérmen de trigo quando a leitura da manhã ficar acima de 10 °C por vários dias"],
 ["Calor, de 20 a 27 °C","Fase de maior apetite: 2 a 4 refeições e mais aeração"]) + """
<p>Em regiões quentes do Brasil, a água pode nunca chegar a 10 °C, e a pausa de inverno não existe. Nas áreas frias do Sul e de serra, ela pode acontecer. Siga o termômetro do seu lago e não um calendário feito para o hemisfério norte.</p>
<h2 id="outros">O que mais a carpa koi come</h2>
""" + tb(["Alimento","Como usar"],
 ["Alface, ervilha sem casca, melancia, laranja","Petisco, 1 ou 2 vezes por semana"],
 ["Minhoca, larva de mosquito congelada, artêmia","Petisco proteico; bom antes da desova"],
 ["Algas, insetos e larvas do lago","Ela encontra sozinha, fuçando o fundo"],
 ["Pão, biscoito e ração de cachorro","Evite: não nutrem e sujam a água"]) + """
<h2 id="nao-come">Carpa koi não quer comer: o que verificar</h2>
<ol>
<li><strong>Temperatura.</strong> Abaixo de 10 °C, recusar comida é normal.</li>
<li><strong>Água.</strong> Teste amônia, nitrito e pH. A falta de apetite costuma ser o primeiro aviso.</li>
<li><strong>Mudança recente.</strong> Peixe novo, transporte ou troca grande de água podem causar alguns dias de jejum.</li>
<li><strong>Ração velha.</strong> Ofereça uma minhoca. Carpa que ignora minhoca em água boa provavelmente está doente.</li>
<li><strong>Desova.</strong> Elas param por alguns dias.</li>
<li><strong>Doença.</strong> Depois de 3 ou 4 dias com água boa, procure feridas, nadadeiras fechadas, peixe se esfregando e <a href="{ictio}">pontos brancos</a>.</li>
</ol>
""",
 "faq": [
  ("Quantas vezes por dia devo alimentar as carpas?", "De 2 a 4 vezes acima de 18 °C, uma vez entre 15 e 18 °C, a cada 2 ou 3 dias entre 10 e 15 °C e nenhuma abaixo de 10 °C."),
  ("Qual é a melhor ração para carpa koi?", "A que combina com a temperatura da água: 32 a 40% de proteína no calor e para jovens, 25 a 32% para adultas em manutenção e gérmen de trigo quando a água está fresca."),
  ("Carpa koi pode comer pão?", "Não é recomendado. O pão não nutre, incha e suja a água. Alface, ervilha sem casca ou melancia são opções melhores."),
  ("Quanto tempo a carpa koi fica sem comer?", "No frio, abaixo de 10 °C, ela passa a estação inteira sem ração. Em água morna, um jejum de mais de 3 ou 4 dias merece investigação."),
  ("Posso dar ração de tilápia para carpa koi?", "Em uma emergência de poucos dias, sim, se o grão couber na boca. Como base, prefira ração para carpas: compare no rótulo a proteína e o primeiro ingrediente.")],
 "method": "As faixas de temperatura, proteína e quantidade vêm do nosso guia em inglês e foram convertidas para Celsius e gramas. São valores de manejo usados por criadores, não prescrição veterinária. A seção sobre o clima brasileiro é uma adaptação nossa: a decisão deve ser sempre pelo termômetro do lago.",
 "refs": [],
}

KOI_VIDA = {
 "path": "/guides/koi-fish-care/lifespan/",
 "keyword": "carpa koi quanto tempo vive",
 "crumb": "Carpa koi: tempo de vida",
 "card": "De 5 a mais de 40 anos: o que muda conforme o lago e como estimar a idade.",
 "group": "lago",
 "tag": "🎏 Carpa koi",
 "title": "Quanto tempo vive uma carpa koi? Idade em lago e aquário",
 "description": "A carpa koi bem cuidada vive de 25 a 35 anos. Veja quanto ela dura em lago pequeno, lago filtrado e aquário, e o que encurta ou prolonga a vida.",
 "h1": "Quanto tempo vive uma carpa koi?",
 "meta": ["⏳ 25 a 35 anos, bem cuidada", "🏞️ 15 a 20 em lago comum", "🇯🇵 Mais de 40 em linhagens japonesas"],
 "image": "/assets/encyclopedia/real/koi-fish-wikimedia-real.jpg",
 "toc": [("tabela","Vida em cada ambiente"),("fatores","O que define a duração"),("idade","Como saber a idade"),("trinta","Como chegar aos 30 anos"),("hanako","A carpa de 226 anos"),("morte","Morte repentina"),("faq","Perguntas frequentes")],
 "body": """
<p>Uma <strong>carpa koi</strong> bem cuidada vive <strong>de 25 a 35 anos</strong>. Em um lago de jardim comum, com qualidade de água irregular, o mais frequente é de 15 a 20 anos. Linhagens japonesas criadas em condições ótimas passam dos 40. Quem compra um filhote do tamanho da palma da mão assume um compromisso de décadas.</p>
<h2 id="tabela">Quanto tempo a carpa koi vive em cada ambiente</h2>
""" + tb(["Condição","Tempo de vida típico"],
 ["Lago pequeno, sem filtro, manutenção irregular","5 a 10 anos"],
 ["Lago de jardim com filtragem adequada","15 a 20 anos"],
 ["Lago bem manejado, água estável, poucos peixes","25 a 35 anos"],
 ["Linhagem japonesa em condições ótimas","40 a 50 anos ou mais"],
 ["Aquário interno permanente","Em geral, menos de 10 anos"]) + """
<p>O aquário fica em último lugar porque a carpa adulta não cabe nele. O crescimento trava, o nitrato se acumula e o organismo sofre. Aquário serve para quarentena ou para filhotes por pouco tempo.</p>
<h2 id="fatores">O que faz uma carpa viver mais ou menos</h2>
<ul>
<li><strong>Qualidade da água.</strong> É o que mais pesa. Amônia baixa, mas constante, encurta a vida sem causar uma crise visível.</li>
<li><strong>Volume e profundidade.</strong> Quanto mais água, menor a oscilação de temperatura e de química.</li>
<li><strong>Frio.</strong> A carpa suporta água fria, desde que haja oxigênio e que ela não seja alimentada abaixo de 10 °C. Veja a <a href="{koifood}">tabela de alimentação por temperatura</a>.</li>
<li><strong>Genética.</strong> Boas linhagens foram selecionadas também pela longevidade. Peixes produzidos em massa, nem sempre.</li>
<li><strong>Doenças trazidas de fora.</strong> Um único peixe sem quarentena pode introduzir o herpesvírus da carpa koi e acabar com o lago.</li>
<li><strong>Predadores e acidentes.</strong> Garças, outros animais e saltos para fora do lago matam mais do que muita doença.</li>
</ul>
<h2 id="idade">Como saber a idade de uma carpa koi</h2>
<p>Não há método confiável que não machuque o peixe. O tamanho ajuda pouco: uma carpa de 45 cm pode ter 3 anos em um lago excelente ou 8 em um lago frio e lotado. As escamas têm anéis de crescimento visíveis com lupa, mas é preciso arrancar uma escama, e a leitura varia de pessoa para pessoa.</p>
<p>Alguns sinais sugerem um animal mais velho: cores mais suaves, corpo grosso em relação ao comprimento e reação lenta à comida. O melhor registro é simples: fotografe cada carpa na chegada, anote a data e repita todo ano.</p>
<h2 id="trinta">Como ajudar sua carpa a chegar aos 30 anos</h2>
<ol>
<li><strong>Comece com um lago grande o bastante.</strong> Nossa referência é de 1.900 litros por carpa adulta e 1,2 m de profundidade, com ralo de fundo e filtragem biológica generosa.</li>
<li><strong>Troque de 10 a 20% da água por semana</strong>, com rotina, e não só quando há problema. Trate o cloro.</li>
<li><strong>Faça quarentena de 3 a 4 semanas</strong> com todo peixe novo, em sistema separado, entre 18 e 24 °C.</li>
<li><strong>Alimente pelo termômetro</strong>, nunca por hábito.</li>
<li><strong>Mantenha a aeração o ano todo</strong> e reforce antes do verão.</li>
<li><strong>Cubra com tela</strong> contra garças e contra saltos na época da desova.</li>
<li><strong>Aja no primeiro sintoma.</strong> Uma ferida tratada na primeira semana é rotina; na quarta, pode não ter volta.</li>
</ol>
<div class="callout">Não sabe quantos litros tem o seu reservatório? Para um tanque retangular, use a <a href="{calc}">calculadora de litros</a> com as medidas internas em centímetros.</div>
<p>Todo lago novo também precisa formar suas bactérias antes de receber peixes caros. O processo é o mesmo da <a href="{ciclo}">ciclagem do aquário</a>, só que em maior volume.</p>
<h2 id="hanako">A carpa que teria vivido 226 anos</h2>
<p>Hanako, uma carpa vermelha da província japonesa de Gifu, ficou famosa em 1966, quando a leitura dos anéis de uma escama indicou 226 anos. O número é repetido em toda parte, mas ninguém consegue confirmá-lo de forma independente. Trate a história como lenda e não como meta.</p>
<h2 id="morte">Por que uma carpa koi morre de repente</h2>
<p>As causas mais comuns são falta de oxigênio em noite quente, pico de amônia ou nitrito depois de falha no filtro, vírus trazido por peixe novo e ataque de predador. <strong>Teste a água na mesma hora:</strong> as leituras mudam em um ou dois dias, e a prova desaparece. Se outras carpas estiverem na superfície buscando ar, aumente a aeração antes de qualquer remédio.</p>
""",
 "faq": [
  ("Quantos anos vive uma carpa koi?", "De 25 a 35 anos com bons cuidados. Em lagos comuns, de 15 a 20 anos. Linhagens japonesas em condições ótimas passam dos 40."),
  ("Quanto tempo vive uma carpa koi em aquário?", "Em geral, menos de 10 anos. O espaço limitado trava o crescimento e acumula nitrato, o que encurta a vida."),
  ("Qual foi a carpa koi mais velha do mundo?", "Hanako, do Japão, teria 226 anos segundo uma leitura de escama feita em 1966. A idade nunca foi confirmada de forma independente."),
  ("Dá para saber a idade da carpa pelo tamanho?", "Não com segurança. Alimentação, temperatura e espaço mudam muito o crescimento: peixes do mesmo tamanho podem ter idades bem diferentes.")],
 "method": "As faixas de idade vêm do nosso guia em inglês e descrevem o que se observa em criação, não garantias. Casos excepcionais são apresentados como relatos quando não há como verificá-los. Volumes foram convertidos para litros e arredondados.",
 "refs": [],
}

KINGUIO_C = {
 "path": "/guides/goldfish-care/",
 "keyword": "como cuidar de kinguio",
 "crumb": "Kinguio: cuidados",
 "card": "Litros, temperatura, filtro, ração e companhia para o peixe-dourado.",
 "group": "kinguio",
 "tag": "🐟 Kinguio (peixe-dourado)",
 "title": "Como cuidar de kinguio: aquário, litros, ração e temperatura",
 "description": "Como cuidar de kinguio, o peixe-dourado: a partir de 110 litros, 20 a 24 °C, filtro, ração, trocas de água, companheiros e sinais de doença.",
 "h1": "Como cuidar de kinguio (peixe-dourado) em aquário",
 "meta": ["📏 A partir de 110 litros", "🌡️ 20 a 24 °C", "⏳ 10 a 15 anos"],
 "image": "/assets/encyclopedia/real/goldfish-wikimedia-real.jpg",
 "toc": [("basico","O essencial"),("litros","Tamanho do aquário"),("redondo","Aquário redondo"),("agua","Água e temperatura"),("racao","Alimentação"),("rotina","Rotina semanal"),("companhia","Companheiros"),("sinais","Sinais de alerta"),("reproducao","Macho ou fêmea"),("faq","Perguntas frequentes")],
 "body": """
<p>Para <strong>cuidar de um kinguio</strong>, comece pelo espaço: um aquário retangular de <strong>110 a 150 litros</strong> para o primeiro peixe de cauda dupla, filtro biológico já ciclado, água entre 20 e 24 °C e ração própria em porções pequenas. O kinguio, também chamado de peixe-dourado ou <em>goldfish</em>, é vendido pequeno, mas pode passar de 15 cm e viver de 10 a 15 anos.</p>
<h2 id="basico">O essencial em uma tabela</h2>
""" + tb(["Item","Referência"],
 ["Nome científico","<em>Carassius auratus</em>"],
 ["Tamanho adulto","15 a 20 cm nos de cauda dupla; 25 a 30 cm ou mais no comum e no cometa"],
 ["Tempo de vida","Em geral 10 a 15 anos; alguns chegam a 30"],
 ["Aquário inicial","110 a 150 litros para um kinguio de cauda dupla"],
 ["Temperatura","20 a 24 °C"],
 ["pH","Estável, entre 6,5 e 7,5 como referência"],
 ["Alimentação","Onívoro: ração para kinguio e complemento vegetal"]) + """
<h2 id="litros">Qual o tamanho do aquário para kinguio?</h2>
<p>Planeje pelo peixe adulto e não pelo filhote da loja. Um kinguio de corpo redondo, como oranda ou cauda-de-véu, fica bem a partir de 110 a 150 litros. O mínimo citado pela SPCA da Nova Zelândia é menor, 75 litros para o primeiro e mais 40 para cada peixe extra, mas o espaço maior perdoa erros e mantém a água estável.</p>
<p>Comum, cometa e shubunkin são rápidos e chegam perto de 30 cm. Para eles, o lugar certo é um lago. Prefira sempre aquário comprido a aquário alto, e confira o volume real na <a href="{calc}">calculadora de litros</a>. Se ainda não escolheu o peixe, compare os <a href="{tiposk}">tipos de kinguio</a>.</p>
<h2 id="redondo">Kinguio pode viver em aquário redondo?</h2>
<p>Não é boa ideia. O aquário redondo tem pouca água, pouca superfície para troca de oxigênio e quase nunca comporta um filtro adequado. Como o kinguio come muito e suja muito, a amônia sobe em poucos dias. O peixe pode resistir por meses e parecer bem, e é isso que mantém o mito vivo.</p>
<h2 id="agua">Água, filtro e temperatura</h2>
""" + tb(["Medida","Alvo","O que fazer se fugir"],
 ["Amônia e nitrito","Zero no teste","Troca parcial e revisão do filtro"],
 ["Nitrato","Abaixo de 50 mg/L","Trocas regulares e menos comida"],
 ["Temperatura","20 a 24 °C, sem oscilação","Sombra e ventilação no calor; aquecedor com termostato no frio"],
 ["pH","Estável","Evite corretores de pH de efeito rápido"]) + """
<p>Faça a <a href="{ciclo}">ciclagem</a> antes de comprar o peixe e escolha um filtro com folga, porque kinguio produz muito resíduo. Água transparente não quer dizer água segura: só o teste mostra a amônia. Em casas com temperatura estável, o aquecedor pode ser dispensável. Se o quarto esfria muito à noite, ele evita a oscilação.</p>
<h2 id="racao">O que dar de comer ao kinguio</h2>
<p>Use ração completa para kinguio como base. A versão que afunda ajuda os peixes lentos a alcançar a comida e reduz o ar engolido na superfície, mas não cura problema de flutuação. Complete com vegetais adequados em pequena quantidade. Dê pouco, veja todos comerem e retire as sobras. Um kinguio sempre parece faminto, então quem controla a porção é você.</p>
<h2 id="rotina">Rotina de cuidados</h2>
<ul><li><strong>Todo dia:</strong> observe apetite, postura, nadadeiras e respiração. Confira o filtro e a temperatura.</li><li><strong>Toda semana:</strong> teste a água e faça uma troca parcial com água sem cloro e na mesma temperatura. O resultado do teste define a quantidade.</li><li><strong>Quando o fluxo cair:</strong> enxágue a espuma do filtro na água retirada do aquário, nunca na torneira.</li></ul>
<p>Se a <a href="{turva}">água ficar turva</a> pouco depois da montagem, reduza a comida e teste a amônia antes de trocar tudo.</p>
<h2 id="companhia">Kinguio pode viver com outros peixes?</h2>
<p>O companheiro mais simples é outro kinguio do mesmo tipo de corpo. Cometas comem antes dos orandas e dos telescópios, que enxergam ou nadam pior. Peixes pequenos podem ser engolidos, e a maioria dos tropicais prefere água mais quente. Betta também não combina: veja por quê em <a href="{betta}">peixes compatíveis com betta</a>. Caramujos e cascudos não substituem a limpeza.</p>
<h2 id="sinais">Sinais de que algo vai mal</h2>
<ul><li>Boca na superfície, respirando rápido: teste a água e aumente a aeração já.</li><li>Nadar de lado, boiar ou afundar sem controle.</li><li>Escamas eriçadas, barriga inchada ou feridas que aumentam.</li><li><a href="{ictio}">Pontos brancos</a> pelo corpo. Nos machos, pontinhos alinhados só nas brânquias podem ser tubérculos de reprodução, que são normais.</li></ul>
<p>Não escolha remédio apenas pelo nome do sintoma. Água ruim causa boa parte desses sinais. Se persistirem com a água em ordem, procure um veterinário que atenda peixes.</p>
<h2 id="reproducao">Kinguio macho ou fêmea?</h2>
<p>O macho adulto pode ter tubérculos brancos nas tampas das brânquias e no primeiro raio das nadadeiras peitorais. A fêmea com ovos fica mais cheia vista de cima. Em peixes jovens ou de corpo muito redondo, nenhum sinal isolado é seguro.</p>
""",
 "faq": [
  ("Quantos litros precisa um kinguio?", "De 110 a 150 litros para o primeiro kinguio de cauda dupla. Comum, cometa e shubunkin crescem mais e ficam melhor em lago."),
  ("Quanto tempo vive um kinguio?", "De 10 a 15 anos, em média, com bons cuidados. Alguns chegam a 30."),
  ("Kinguio precisa de aquecedor?", "Nem sempre. Se a água fica estável entre 20 e 24 °C, não. Onde o ambiente esfria ou oscila muito, um aquecedor com termostato ajuda."),
  ("Kinguio precisa de filtro?", "Sim. Ele produz muito resíduo, e o filtro abriga as bactérias que transformam a amônia. Bomba de ar oxigena a água, mas sozinha não faz esse trabalho."),
  ("Por que o kinguio muda de cor?", "Filhotes escuros podem levar de um a dois anos para mostrar a cor adulta. Mudança repentina com apatia, manchas ou falta de apetite pede teste da água.")],
 "method": "Este guia resume nossa página em inglês, baseada em orientações da RSPCA Austrália, da SPCA da Nova Zelândia e do Manual Veterinário Merck. Os litros são uma referência cautelosa de planejamento, não uma garantia de lotação. O conteúdo não faz diagnóstico.",
 "refs": [("RSPCA Austrália: cuidados com goldfish (em inglês)","https://kb.rspca.org.au/categories/companion-animals/fish/how-should-i-care-for-my-goldfish"),("SPCA Nova Zelândia: cuidados com goldfish (em inglês)","https://www.spca.nz/advice-and-welfare/article/caring-for-goldfish"),("Manual Veterinário Merck: doenças de peixes (em inglês)","https://www.merckvetmanual.com/all-other-pets/fish/disorders-and-diseases-of-fish")],
}

KINGUIO_T = {
 "path": "/guides/goldfish-care/types/",
 "keyword": "tipos de kinguio",
 "crumb": "Tipos de kinguio",
 "card": "Cometa, oranda, telescópio, ranchu e outros: como reconhecer e qual escolher.",
 "group": "kinguio",
 "tag": "🐟 Kinguio (peixe-dourado)",
 "title": "Tipos de kinguio: cometa, oranda, telescópio e mais 12",
 "description": "Conheça os tipos de kinguio e aprenda a diferenciar cometa, oranda, telescópio, ranchu e cabeça-de-leão. Veja quais vivem em aquário ou lago.",
 "h1": "Tipos de kinguio: como reconhecer cada um",
 "meta": ["🐟 Todos são uma só espécie", "🔎 Olhe cauda, dorso e cabeça", "🏞️ Alguns pedem lago"],
 "image": "/assets/encyclopedia/real/goldfish-wikimedia-real.jpg",
 "toc": [("tabela","Tabela de tipos"),("escolher","Qual escolher"),("simples","Cauda simples"),("dorsal","Com nadadeira dorsal"),("sem-dorsal","Sem nadadeira dorsal"),("oranda","Oranda, cabeça-de-leão ou ranchu"),("cores","Cores e kinguio azul"),("faq","Perguntas frequentes")],
 "body": """
<p>Os <strong>tipos de kinguio</strong> se dividem em três grupos fáceis de reconhecer: <strong>cauda simples</strong> (comum, cometa e shubunkin), <strong>cauda dupla com nadadeira dorsal</strong> (oranda, telescópio, ryukin e outros) e <strong>cauda dupla sem dorsal</strong> (ranchu, cabeça-de-leão, olho-de-bolha). Todos são da mesma espécie, <em>Carassius auratus</em>. Não existe um total oficial: uma referência britânica descreve cerca de 20 variedades principais e cita por volta de 300 reconhecidas na China.</p>
<h2 id="tabela">Tabela dos tipos de kinguio</h2>
<p>Os nomes variam de loja para loja, e peixes mestiços podem não se encaixar em nenhuma linha.</p>
""" + tb(["Tipo","Como reconhecer","Cuidado principal"],
 ["<strong>Comum</strong>","Corpo longo, cauda simples e curta","Chega a 30 cm; melhor em lago"],
 ["<strong>Cometa</strong>","Corpo fino, cauda simples longa e pontuda","Muito rápido; melhor em lago"],
 ["<strong>Shubunkin</strong>","Cauda simples, corpo malhado com fundo azulado","Chega a 30 cm; melhor em lago"],
 ["<strong>Cauda-de-leque</strong> (fantail)","Corpo arredondado, cauda dupla erguida","Bom primeiro kinguio de aquário"],
 ["<strong>Ryukin</strong>","Cabeça pontuda e corcova logo atrás","Observe o equilíbrio ao nadar"],
 ["<strong>Oranda</strong>","Capuz carnudo na cabeça, com dorsal","O capuz não pode cobrir olhos e brânquias"],
 ["<strong>Oranda red cap</strong>","Corpo branco e “boné” vermelho","Mesmo cuidado com o capuz"],
 ["<strong>Escama-de-pérola</strong>","Corpo quase esférico, escamas em relevo","Evite decoração áspera"],
 ["<strong>Cauda-de-véu</strong> (veiltail)","Cauda longa, quase sem recorte","Sem correnteza forte nem peixes que mordem nadadeiras"],
 ["<strong>Telescópio</strong>","Olhos salientes para os lados","Proteja os olhos e facilite a comida"],
 ["<strong>Black moor</strong>","Telescópio de corpo preto","Igual ao telescópio"],
 ["<strong>Cabeça-de-leão</strong> (lionhead)","Capuz, sem dorsal, dorso quase reto","Capuz, equilíbrio e comida"],
 ["<strong>Ranchu</strong>","Capuz, sem dorsal, dorso que desce em curva","Capuz, equilíbrio e comida"],
 ["<strong>Celestial</strong>","Olhos virados para cima, sem dorsal","Enxerga mal; problema de bem-estar"],
 ["<strong>Olho-de-bolha</strong>","Bolsas de líquido sob os olhos","As bolsas se ferem; compra desaconselhada"]) + """
<h2 id="escolher">Qual tipo de kinguio escolher?</h2>
<ul>
<li><strong>Para lago:</strong> comum, cometa ou shubunkin. São resistentes, velozes e precisam de espaço.</li>
<li><strong>Para o primeiro aquário:</strong> cauda-de-leque. Tem corpo arredondado, mas sem capuz nem olhos salientes.</li>
<li><strong>Para um grupo:</strong> junte peixes com velocidade e visão parecidas. Um cometa deixa um telescópio sem comida.</li>
</ul>
<p>Antes de pagar, peça para ver o peixe nadar e comer. Recuse os que tombam, afundam, sobem sem controle ou não acham a ração. Planeje de 110 a 150 litros para o primeiro de cauda dupla: os detalhes estão em <a href="{kinguio}">como cuidar de kinguio</a>.</p>
<h2 id="simples">Kinguios de cauda simples</h2>
<p>O <strong>comum</strong> tem a forma mais natural. Muitos nascem escuros e levam de um a dois anos para ganhar a cor adulta. O <strong>cometa</strong> é mais fino, com cauda profundamente bifurcada. O <strong>shubunkin</strong> se destaca pelo colorido malhado: o de Londres tem nadadeiras curtas como as do comum, e o de Bristol tem cauda grande em forma de coração.</p>
<h2 id="dorsal">Kinguios de cauda dupla com nadadeira dorsal</h2>
<p>Têm corpo curto e nadam mais devagar. O <strong>ryukin</strong> é alto e tem a corcova característica. O <strong>escama-de-pérola</strong> parece uma bolinha coberta de contas. O <strong>telescópio</strong> e o <strong>black moor</strong> enxergam pouco, por isso retire enfeites pontiagudos e proteja a entrada do filtro. A cor preta do black moor pode mudar com a idade.</p>
<h2 id="sem-dorsal">Kinguios sem nadadeira dorsal</h2>
<p>A dorsal funciona como quilha e ajuda o peixe a não rolar. Estudos citados pela organização Science for Animal Welfare indicam que kinguios sem ela nadam mais devagar e com menos estabilidade. Por isso, escolha companheiros calmos e alimente em um ponto fixo.</p>
<div class="callout callout-warn"><strong>Aparência pode custar saúde.</strong> As bolsas do olho-de-bolha se rompem e infeccionam com facilidade, e o celestial sofre perda progressiva da visão. A SPCA da Nova Zelândia cita o olho-de-bolha como exemplo de característica prejudicial. Sugerimos escolher outro tipo.</div>
<h2 id="oranda">Oranda, cabeça-de-leão ou ranchu: qual é a diferença?</h2>
""" + tb(["Detalhe","Oranda","Cabeça-de-leão","Ranchu"],
 ["Nadadeira dorsal","Tem","Não tem","Não tem"],
 ["Dorso","Arredondado","Quase reto","Curva forte perto da cauda"],
 ["Cauda","Dupla e longa","Dupla, curta e erguida","Dupla, curta e aberta para os lados"]) + """
<p>Nos três, o capuz pode crescer. Verifique se ele cobre os olhos ou aperta as brânquias e procure feridas. Nunca corte o capuz em casa: um veterinário de peixes decide se é preciso intervir.</p>
<h2 id="cores">Cores e o kinguio azul</h2>
<p>Azul é cor, não tipo. O “azul” metálico vendido em lojas costuma ser <strong>cinza</strong>: um peixe com menos pigmento escuro que o preto. Já nos malhados, o azul-claro aparece quando o pigmento escuro está fundo, sob escamas transparentes. No padrão britânico, pelo menos 25% do corpo do shubunkin Bristol deve ser azul.</p>
<p>A cor pode mudar. Um estudo de 2022 com kinguios azulados observou peixes que ficaram pretos ou brancos, associados ao movimento do pigmento na pele. Se a mudança for repentina e vier com manchas, nadadeiras fechadas ou falta de apetite, teste a água e procure sinais de <a href="{ictio}">íctio</a>.</p>
""",
 "faq": [
  ("Quantos tipos de kinguio existem?", "Não há número fixo. Uma referência britânica descreve cerca de 20 variedades principais e menciona por volta de 300 na China. Todas são Carassius auratus."),
  ("Qual o melhor kinguio para iniciantes?", "Para aquário, o cauda-de-leque. Para lago, comum, cometa ou shubunkin."),
  ("Kinguio cometa pode viver em aquário?", "Filhotes, por algum tempo. Adulto, ele chega perto de 30 cm e nada rápido, por isso o lago é mais adequado."),
  ("Posso misturar tipos de kinguio?", "Misture só os de ritmo parecido. Os de cauda simples alcançam a comida antes dos de corpo redondo."),
  ("Kinguio azul existe?", "Sim, como cor. O azul metálico costuma ser cinza, e o azul-claro aparece em kinguios malhados como o shubunkin.")],
 "method": "As descrições seguem os padrões britânicos de variedades, que retratam o peixe ideal de exposição: o da loja pode ser diferente. As observações de bem-estar vêm de entidades de proteção animal. Os nomes em português são os mais usados no comércio e podem variar por região.",
 "refs": [("Goldfish Types: variedades e padrões (em inglês)","https://goldfish-types.info/goldfish-types/gf-m.htm"),("Guia de cores de goldfish (em inglês)","https://goldfish-types.info/goldfish-info/goldfish_colour_chart.htm"),("Liu et al., 2022: mudança de cor em goldfish (em inglês)","https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9603685/"),("Science for Animal Welfare: ausência de dorsal (em inglês)","https://scienceforanimalwelfare.org/species/fish/lionhead-goldfish/absent-dorsal-fin/"),("SPCA Nova Zelândia: cuidados com goldfish (em inglês)","https://www.spca.nz/advice-and-welfare/article/caring-for-goldfish")],
}

BETTA_T = {
 "path": "/guides/betta-fish-care/types/",
 "keyword": "tipos de betta",
 "crumb": "Tipos de betta",
 "card": "Caudas, cores e bettas selvagens, com os tipos mais fáceis e os que pedem cautela.",
 "group": "betta",
 "tag": "🐠 Betta",
 "title": "Tipos de betta: caudas, cores e qual escolher",
 "description": "Conheça os tipos de betta: 13 formatos de cauda, do véu ao plakat, cores como koi, dragon e marble, betta gigante e espécies selvagens.",
 "h1": "Tipos de betta: formatos de cauda, cores e espécies",
 "meta": ["🎏 13 tipos de cauda", "🎨 12 padrões de cor", "🌏 Mais de 70 espécies selvagens"],
 "image": "/assets/encyclopedia/real/betta-fish-wikimedia-real.jpg",
 "toc": [("nomes","Como ler os nomes"),("caudas","Tipos de cauda"),("cores","Cores e padrões"),("marble","Betta que muda de cor"),("tamanho","Gigante e balão"),("selvagens","Bettas selvagens"),("cuidados","O que muda nos cuidados"),("escolher","Qual escolher"),("faq","Perguntas frequentes")],
 "body": """
<p>Quase todos os <strong>tipos de betta</strong> vendidos em lojas são a mesma espécie, <em>Betta splendens</em>. O que muda é o <strong>formato da cauda</strong> (véu, halfmoon, crowntail, plakat), a <strong>cor</strong> (koi, marble, dragon) e o <strong>tamanho</strong>. Os bettas selvagens são outra história: ali se trata de espécies realmente diferentes.</p>
<h2 id="nomes">Como ler o nome de um betta</h2>
<p>Cada parte do nome descreve uma coisa, e elas se combinam. “Halfmoon plakat koi”, por exemplo, é um betta de nadadeiras curtas (plakat), com cauda que abre 180° (halfmoon) e manchas de carpa (koi). São categorias de criadores e de exposição, não classificação científica. Por isso, a fronteira entre tipos vizinhos é convenção.</p>
<h2 id="caudas">Tipos de cauda de betta</h2>
""" + tb(["Cauda","Como é","Observação"],
 ["<strong>Véu</strong> (veiltail)","Longa, assimétrica e caída","O mais comum e barato"],
 ["<strong>Delta</strong>","Triangular, bem abaixo de 180°","Simétrica, ao contrário do véu"],
 ["<strong>Super delta</strong>","Abre mais, sem chegar a 180°","Muitas vezes vendida como halfmoon"],
 ["<strong>Halfmoon</strong>","Abre 180°, em forma de D","Referência em exposições; nadadeira pesada"],
 ["<strong>Over halfmoon</strong>","Passa de 180°","O peixe pode ter dificuldade para sustentá-la"],
 ["<strong>Rosetail / feathertail</strong>","Raios muito ramificados, borda de rosa","Associada a mordidas na própria cauda"],
 ["<strong>Crowntail</strong> (coroa)","Raios expostos, como espinhos","Enrosca e quebra com facilidade"],
 ["<strong>Combtail</strong>","Pontas curtas só na borda","Versão suave da crowntail"],
 ["<strong>Cauda dupla</strong>","Dois lobos separados","Corpo mais curto; pode atrapalhar o nado"],
 ["<strong>Plakat</strong>","Curta, próxima da forma selvagem","Nada melhor; confundido com fêmea"],
 ["<strong>Halfmoon plakat</strong>","Curta, com abertura de 180°","Visual de halfmoon sem o peso"],
 ["<strong>Espada</strong> (spade)","Termina em ponta","Rara em lojas"],
 ["<strong>Redonda</strong>","Leque de borda curva","Sem os lados retos da delta"]) + """
<p><strong>Dumbo</strong>, ou orelha-de-elefante, não é cauda: descreve nadadeiras peitorais enormes, que aparecem em qualquer tipo, em machos e fêmeas.</p>
<h2 id="cores">Cores e padrões</h2>
""" + tb(["Padrão","Descrição"],
 ["Sólido","Uma única cor no corpo e nas nadadeiras"],
 ["Bicolor","Corpo de uma cor, nadadeiras de outra"],
 ["Cambojano","Corpo claro, cor de pele, e nadadeiras fortes"],
 ["Butterfly","Nadadeiras com faixa clara na borda e divisão nítida"],
 ["Marble","Manchas irregulares que mudam ao longo da vida"],
 ["Koi e galaxy koi","Manchas vermelhas, pretas e brancas; a galaxy tem pontos brilhantes"],
 ["Dragon","Escamas grossas e metálicas sobre a cor do corpo"],
 ["Mustard gas","Corpo azul-escuro e nadadeiras amarelas ou laranja"],
 ["Copper","Brilho metálico que muda com a luz"],
 ["Piebald","Rosto claro em corpo escuro"],
 ["Dálmata","Pintas nas nadadeiras sobre fundo claro"],
 ["Selvagem","Marrom e verde discretos, com reflexo vermelho e azul"]) + """
<h2 id="marble">Por que o betta koi ou marble muda de cor</h2>
<p>É esperado. Entre criadores, o padrão marble é atribuído a um elemento genético móvel, que liga e desliga o pigmento em áreas do corpo. O betta azul de hoje pode estar meio vermelho em seis meses, com saúde perfeita. Quem compra um koi deve saber que o desenho não é definitivo.</p>
<p>O que <strong>não</strong> é normal: perda geral de cor com nadadeiras fechadas, listras escuras de estresse ou bordas desfiadas. Nesses casos, teste a água antes de pensar em remédio.</p>
<div class="callout callout-warn"><strong>Betta dragon: olhe os olhos.</strong> As escamas grossas podem crescer sobre os olhos e tirar a visão aos poucos, problema conhecido como <em>diamond eye</em>. Não há tratamento. Na loja, recuse o peixe que já tenha uma película metálica no olho.</div>
<h2 id="tamanho">Betta gigante, king e balão</h2>
<ul><li><strong>Comum:</strong> cerca de 7 cm de corpo, sem contar a cauda.</li><li><strong>King:</strong> nome comercial, em geral um plakat grande.</li><li><strong>Gigante:</strong> até uns 10 cm. Pede 40 litros ou mais e porções maiores. Costuma ser vendido jovem, ainda com tamanho de betta comum.</li><li><strong>Balão:</strong> a coluna é encurtada de propósito. O formato está associado a problemas de flutuação, e não recomendamos a compra.</li></ul>
<h2 id="selvagens">Tipos de betta selvagem</h2>
<p>O gênero <em>Betta</em> tem mais de 70 espécies descritas. Estas são algumas das criadas em aquário:</p>
""" + tb(["Espécie","Tamanho e água","Reprodução"],
 ["<em>B. imbellis</em>","6 cm; 20 a 28 °C","Ninho de bolhas"],
 ["<em>B. smaragdina</em>","6 cm; 22 a 28 °C","Ninho de bolhas"],
 ["<em>B. mahachaiensis</em>","6 cm; água dura, pH 7,0 a 8,5","Ninho de bolhas"],
 ["<em>B. macrostoma</em>","10 cm; 20 a 25 °C, pH 4,0 a 6,0","O macho incuba na boca"],
 ["<em>B. albimarginata</em>","3 cm; 23 a 28 °C","O macho incuba na boca"]) + """
<p>Use tampa sem frestas, porque eles saltam muito, e não misture espécies: várias cruzam entre si.</p>
<h2 id="cuidados">O tipo muda os cuidados?</h2>
<p>Menos do que o vendedor sugere. Todo <em>Betta splendens</em> precisa de pelo menos 20 litros, de 24 a 27 °C, aquário <a href="{ciclo}">ciclado</a> e dieta rica em proteína. A cor não muda nada. A nadadeira, sim:</p>
""" + tb(["Tipo","O que adaptar"],
 ["Véu, halfmoon, over halfmoon","Fluxo fraco e folhas largas perto da superfície para descansar"],
 ["Rosetail","O mesmo, e atenção a pedaços faltando na cauda"],
 ["Crowntail","Plantas naturais ou de seda, nunca de plástico"],
 ["Plakat","Tampa bem fechada: ele nada e salta melhor"],
 ["Gigante","40 litros ou mais"]) + """
<h2 id="escolher">Qual tipo de betta escolher?</h2>
<ul><li><strong>Primeiro betta:</strong> plakat ou véu. São resistentes e fáceis de achar.</li><li><strong>Cauda bonita com menos problemas:</strong> halfmoon plakat.</li><li><strong>Algo diferente:</strong> koi, sabendo que o desenho muda.</li><li><strong>Melhor evitar no começo:</strong> rosetail, balão e espécies selvagens.</li></ul>
<p>Pretende colocar outros peixes? Confira antes os <a href="{betta}">peixes compatíveis com betta</a>: caudas longas atraem mordidas. E meça os litros reais na <a href="{calc}">calculadora</a>.</p>
""",
 "faq": [
  ("Quantos tipos de betta existem?", "Os criadores reconhecem cerca de 13 tipos de cauda e uma dúzia de padrões de cor, que se combinam. À parte, o gênero Betta tem mais de 70 espécies descritas."),
  ("Qual é o tipo de betta mais comum?", "O betta véu, ou veiltail. A cauda longa e caída é geneticamente dominante, o que torna a criação barata."),
  ("Qual é o betta mais raro?", "Entre os domésticos, linhagens estáveis de over halfmoon com qualidade de exposição. Entre os selvagens, o Betta macrostoma costuma ser o mais citado."),
  ("Plakat é macho ou fêmea?", "Pode ser os dois. Plakat é o nome da nadadeira curta, e muitos machos são vendidos como fêmeas por engano."),
  ("Qual o melhor betta para iniciantes?", "O plakat. A nadadeira curta facilita o nado, enrosca menos e sofre menos mordidas.")],
 "method": "Tamanhos, temperaturas e tipo de reprodução das espécies vêm das fichas do Seriously Fish. Nomes de caudas e cores são convenções de criadores. Os alertas sobre rosetail, dragon e balão refletem relatos de criadores, não estudos publicados.",
 "refs": [("Seriously Fish: Betta splendens (em inglês)","https://www.seriouslyfish.com/species/betta-splendens/"),("Seriously Fish: Betta imbellis (em inglês)","https://www.seriouslyfish.com/species/betta-imbellis/"),("Seriously Fish: Betta mahachaiensis (em inglês)","https://www.seriouslyfish.com/species/betta-mahachaiensis/"),("Seriously Fish: Betta macrostoma (em inglês)","https://www.seriouslyfish.com/species/betta-macrostoma/")],
}

LINKS = {"calc": CALC, "ciclo": CICLO, "ictio": ICTIO, "turva": TURVA, "betta": BETTA, "tiposb": TIPOSB, "kinguio": KINGUIO, "tiposk": TIPOSK, "koifood": KOIFOOD, "koilife": KOILIFE}
PAGES = [PALHACO, KOI_COMIDA, KOI_VIDA, KINGUIO_C, KINGUIO_T, BETTA_T]
