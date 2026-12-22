"""pt-BR guides, batch 3 (2026-12-22): setup, ammonia, algae, fin rot, guppy, koi.
{placeholders} are resolved to /pt-br/ paths by guides_more.py."""
from guides_b1 import tb
DATE = "2026-12-22"
R = "/assets/encyclopedia/real/"
MERCKB = ("Manual Veterinário Merck: doenças bacterianas de peixes (em inglês)", "https://www.merckvetmanual.com/exotic-and-laboratory-animals/aquarium-fish/bacterial-diseases-of-fish")
UFAM = ("UF/IFAS FA031: amônia em sistemas aquáticos (em inglês)", "https://ask.ifas.ufl.edu/publication/FA031")
UFAB = ("UF/IFAS FA084: uso de antibióticos em peixes ornamentais (em inglês)", "https://ask.ifas.ufl.edu/publication/FA084")

SETUP = {
 "path": "/guides/how-to-set-up-a-fish-tank/", "date": DATE,
 "keyword": "como montar um aquário",
 "crumb": "Como montar um aquário",
 "card": "Lista do que comprar e 8 passos, do móvel ao primeiro peixe.",
 "group": "basico", "tag": "🛠️ Primeiro aquário", "image": R + "neon-tetra-wikimedia-real.jpg",
 "title": "Como montar um aquário de água doce: passo a passo",
 "description": "Como montar um aquário de água doce para iniciantes: lista do que comprar, tamanho, peso, 8 passos na ordem certa e quando colocar os peixes.",
 "h1": "Como montar um aquário de água doce, passo a passo",
 "meta": ["🕓 Montagem em uma tarde", "⏳ 4 a 8 semanas até os peixes", "📏 60 a 80 litros para começar"],
 "toc": [("resumo","Resumo em 8 passos"),("tamanho","Que tamanho escolher"),("lista","O que comprar"),("local","Onde colocar"),("passos","Passo a passo"),("pequeno","Aquário pequeno"),("plantado","E o plantado?"),("depois","Primeiras semanas"),("erros","Erros comuns"),("faq","Perguntas frequentes")],
 "body": """
<p>Para <strong>montar um aquário</strong> de água doce, a ordem importa: apoio nivelado, substrato lavado, filtro e aquecedor, decoração, água com anticloro, ciclagem e só então os peixes. A montagem leva algumas horas. A <strong>ciclagem leva semanas</strong>, e é ela que decide se os primeiros peixes vão sobreviver.</p>
<h2 id="resumo">Resumo em 8 passos</h2>
<ol><li>Escolha os peixes e, a partir deles, o tamanho do aquário.</li><li>Ponha o aquário vazio em um móvel firme e nivelado.</li><li>Lave o substrato, sem sabão.</li><li>Instale filtro, aquecedor e termômetro, ainda desligados.</li><li>Monte pedras, troncos e plantas.</li><li>Encha com água tratada com anticloro e ligue tudo.</li><li>Cicle até amônia e nitrito ficarem em zero.</li><li>Coloque poucos peixes de cada vez e continue testando.</li></ol>
<h2 id="tamanho">Que tamanho escolher</h2>
<p>Para um primeiro aquário comunitário, <strong>60 a 80 litros</strong> é um bom começo: a água muda devagar e perdoa mais. Pense no tamanho <strong>adulto</strong> do peixe, e não no da loja. Um kinguio ou um <a href="{oscar}">oscar</a> pedem muito mais. Descubra o volume a partir das medidas na <a href="{calc}">calculadora de litros</a>.</p>
<p>Prefira o comprido ao alto. Com o mesmo volume, há mais área para nadar e mais troca de oxigênio na superfície.</p>
<h2 id="lista">O que comprar</h2>
""" + tb(["Item","Para que serve","Precisa?"],
 ["Aquário com tampa","Peixes saltam, e a água evapora","Sim"],
 ["Móvel próprio ou reforçado","Cada litro pesa 1 kg","Sim"],
 ["Filtro","Limpa a água e abriga as bactérias","Sim"],
 ["Anticloro","Neutraliza cloro e cloramina da torneira","Sim"],
 ["Testes de amônia, nitrito, nitrato e pH","Dizem quando é seguro pôr peixes","Sim"],
 ["Termômetro","Confere o aquecedor","Sim"],
 ["Aquecedor com termostato","Mantém a água estável","Para peixes tropicais, se a água esfria"],
 ["Substrato: areia ou cascalho","De 5 a 7 cm","Recomendado"],
 ["Luminária","Ver os peixes e manter plantas","Recomendado"],
 ["Sifão, balde só do aquário e rede","Manutenção","Sim"]) + """
<h2 id="local">Onde colocar</h2>
<ul><li><strong>Peso:</strong> 80 litros são 80 kg só de água, fora vidro, móvel e pedras.</li><li><strong>Longe do sol direto,</strong> que aquece a água e alimenta algas.</li><li><strong>Longe do ar-condicionado,</strong> do fogão e de portas.</li><li><strong>Fio com alça de gotejamento:</strong> ele deve descer abaixo da tomada e só depois subir, para a água não escorrer até ela.</li><li><strong>Espaço atrás</strong> para mexer no filtro. Aquário cheio não se arrasta.</li></ul>
<h2 id="passos">Como montar um aquário: passo a passo</h2>
<h3>1. Apoio e nível</h3><p>Coloque o aquário vazio no lugar definitivo e confira com um nível de bolha nas duas direções. Corrija agora, porque cheio não dá.</p>
<h3>2. Lavagem</h3><p>Enxágue o aquário e o substrato só com água, até ela sair limpa. <strong>Nunca use sabão ou detergente</strong>: um resíduo pequeno pode matar os peixes.</p>
<h3>3. Equipamentos</h3><p>Prenda o filtro e deixe o aquecedor perto da saída dele. Não ligue nada ainda: aquecedor fora da água pode rachar.</p>
<h3>4. Decoração</h3><p>Apoie pedras pesadas no fundo, e não em cima da areia solta. Faça pelo menos um esconderijo. Anúbia, samambaia-de-java e musgo-de-java são plantas fáceis e aceitam pouca luz.</p>
<h3>5. Água</h3><p>Encha devagar sobre um prato, para não cavar o substrato. Use anticloro que trate <strong>cloro e cloramina</strong>, na dose do volume real. Deixar a água “descansar” elimina parte do cloro, mas não resolve a cloramina.</p>
<h3>6. Ligar e observar</h3><p>Ligue filtro e aquecedor, procure vazamentos e confira a temperatura por 24 horas. Isso testa os aparelhos; ainda não é a ciclagem.</p>
<h3>7. Ciclagem</h3><p>Alimente as bactérias com uma fonte de amônia e teste até <strong>amônia e nitrito voltarem a zero em 24 horas</strong>. Em geral, leva de 4 a 8 semanas. Doses, tabela e calculadora estão em <a href="{ciclo}">ciclagem de aquário</a>.</p>
<h3>8. Primeiros peixes</h3><p>Boie o saco fechado para igualar a temperatura e comece com um grupo pequeno de uma espécie só. Teste a água todo dia na primeira semana e espere ela ficar estável antes de comprar mais.</p>
<h2 id="pequeno">Como montar um aquário pequeno</h2>
<p>Os passos são os mesmos, mas a margem de erro é menor. Em 20 litros, a opção clássica é <strong>um único betta</strong>, com filtro suave e aquecedor. Veja <a href="{bettahub}">como cuidar de peixe betta</a>. Aquário minúsculo não é mais fácil: a amônia sobe em horas.</p>
<h2 id="plantado">E para montar um aquário plantado?</h2>
<p>A diferença está na base: substrato fértil embaixo, areia ou cascalho em cima, luz por 7 a 8 horas com temporizador e plantas desde o primeiro dia. Comece com espécies que não exigem CO₂. Luz longa e CO₂ instável são convites para a <a href="{peteca}">alga peteca</a>.</p>
<h2 id="depois">As primeiras semanas com peixes</h2>
<ul><li>Teste amônia e nitrito todos os dias na primeira semana e depois uma vez por semana.</li><li>Apareceu amônia? Siga <a href="{amonia}">como baixar a amônia</a>.</li><li>Troque uma parte da água toda semana, com anticloro e na mesma temperatura.</li><li><a href="{turva}">Água turva</a> no início costuma ser passageira, mas teste mesmo assim.</li></ul>
<h2 id="erros">Erros comuns de iniciante</h2>
<ul><li>Comprar o aquário e os peixes no mesmo dia.</li><li>Confiar na água transparente. Amônia não tem cor.</li><li>Trocar toda a mídia do filtro de uma vez e perder as bactérias.</li><li>Alimentar demais.</li><li>Desligar o filtro à noite.</li></ul>
""",
 "faq": [
  ("Quanto tempo esperar para colocar os peixes no aquário?", "Até o teste mostrar amônia e nitrito zerados 24 horas depois de uma dose de amônia. Isso costuma levar de 4 a 8 semanas em um aquário novo."),
  ("Qual o melhor tamanho de aquário para iniciantes?", "De 60 a 80 litros para um comunitário de peixes pequenos. Para um único betta, 20 litros ou mais."),
  ("Pode usar água da torneira no aquário?", "Pode, com anticloro que trate cloro e cloramina, na dose do volume real."),
  ("Precisa deixar o filtro ligado o dia todo?", "Sim, 24 horas por dia. As bactérias do filtro dependem do fluxo de água com oxigênio."),
  ("Acelerador biológico dispensa a ciclagem?", "Não. Ele pode encurtar o processo, mas só os testes confirmam que o aquário está pronto.")],
 "method": "Resumimos o nosso guia em inglês e conferimos as recomendações de local e segurança no PetMD e na Interpet. O tamanho sugerido foi convertido de 20 galões (cerca de 76 litros).",
 "refs": [("PetMD: Setting Up a Freshwater Aquarium (em inglês)", "https://www.petmd.com/fish/setting-freshwater-aquarium"), ("Interpet: Locating and starting your new aquarium (em inglês)", "https://interpet.co.uk/support/we-can-help-you-with/starting-out/locating-and-starting-your-new-aquarium/")],
}

AMONIA = {
 "path": "/guides/how-to-lower-ammonia-in-aquarium/", "date": DATE,
 "keyword": "como baixar amônia do aquário",
 "crumb": "Como baixar a amônia",
 "card": "O que fazer hoje, tabela de níveis por ppm e como achar a causa.",
 "group": "basico", "tag": "🧪 Qualidade da água", "image": R + "neon-tetra-wikimedia-real.jpg",
 "title": "Amônia alta no aquário: o que fazer e como baixar rápido",
 "description": "Amônia alta no aquário? Troque 50% da água, use condicionador e pare a ração por 24 h. Veja os níveis em ppm, o efeito do pH e como achar a causa.",
 "h1": "Como baixar a amônia do aquário",
 "meta": ["💧 Primeiro: troca de 50%", "🎯 Meta: 0 ppm", "⚠️ pH alto = mais tóxica"],
 "toc": [("agora","O que fazer agora"),("niveis","Níveis em ppm"),("passo","Passo a passo"),("ph","pH e temperatura"),("causa","Por que subiu"),("nitrito","Amônia e nitrito juntos"),("produtos","Removedores funcionam?"),("marinho","Aquário marinho"),("pronto","Quando está resolvido"),("faq","Perguntas frequentes")],
 "body": """
<p>Para <strong>baixar a amônia do aquário</strong> hoje, troque <strong>50% da água</strong> por água sem cloro e na mesma temperatura, use um condicionador que neutralize amônia e suspenda a comida por 24 horas. Isso ganha tempo. A solução definitiva é descobrir por que o filtro não está dando conta.</p>
<h2 id="agora">Amônia alta: o que fazer agora</h2>
<ol><li>Teste amônia, nitrito, pH e temperatura.</li><li>Troque 50% da água.</li><li>Dose o condicionador para o <strong>volume total</strong> do aquário.</li><li>Não alimente por 24 horas.</li><li>Procure peixe, caramujo ou planta em decomposição, inclusive dentro do filtro.</li><li>Teste de novo em 1 hora e depois a cada 12 a 24 horas.</li></ol>
<h2 id="niveis">Níveis de amônia: o que cada número significa</h2>
<p>Os testes de aquário medem a <strong>amônia total</strong>. Em um aquário ciclado, o certo é zero. Estas faixas valem para pH perto de 7 a 7,6:</p>
""" + tb(["Amônia total","O que indica","O que fazer"],
 ["0 ppm","Normal","Mantenha a rotina"],
 ["0,25 ppm","Aviso","Troque 25 a 50%, alimente menos e procure a causa"],
 ["0,5 a 1 ppm","Prejudica com o tempo, sobretudo com pH acima de 7,5","Troque 50% hoje, use condicionador e teste todo dia"],
 ["2 ppm ou mais","Emergência","Troque 50% agora e de novo mais tarde; aumente a aeração"]) + """
<h2 id="passo">Por que cada passo ajuda</h2>
""" + tb(["Passo","Motivo"],
 ["Trocar metade da água","Retira cerca de metade da amônia na hora"],
 ["Condicionador","Segura a amônia em forma menos tóxica por 24 a 48 horas"],
 ["Suspender a comida","Menos resíduo entrando"],
 ["Não lavar o filtro agora","As bactérias que você precisa estão nele"],
 ["Pedra porosa ligada","Peixes e bactérias precisam de oxigênio"],
 ["Bactérias em frasco","Podem ajudar um filtro novo ou danificado a se recuperar"]) + """
<div class="callout callout-warn"><strong>Aquário antigo com pH abaixo de 6,5?</strong> Troque só 25% por vez e use o condicionador antes. Em água ácida, quase toda a amônia está na forma menos tóxica. Uma troca grande com água de pH 7,5 pode torná-la tóxica em minutos.</div>
<h2 id="ph">Por que o pH muda tudo</h2>
<p>A cada ponto que o pH sobe, a parte tóxica (NH₃) fica cerca de dez vezes maior. O calor também aumenta essa parte. Porcentagem tóxica da amônia total em água doce:</p>
""" + tb(["pH","20 °C","25 °C","28 °C"],
 ["6,5","0,13%","0,18%","0,22%"],["7,0","0,39%","0,56%","0,69%"],["7,5","1,2%","1,8%","2,2%"],["8,0","3,8%","5,4%","6,6%"],["8,5","11%","15%","18%"]) + """
<p><strong>Exemplo:</strong> 1 ppm em pH 7 e 25 °C tem cerca de 0,006 ppm de amônia tóxica. O mesmo 1 ppm em pH 8 tem 0,054 ppm, nível em que as brânquias já podem ser lesadas em uma exposição longa.</p>
<h2 id="causa">Por que a amônia subiu</h2>
""" + tb(["Causa","Como perceber","Solução"],
 ["Aquário novo","Montado há menos de 6 semanas; nitrito também sobe","Trocas pequenas e frequentes; complete a ciclagem"],
 ["Filtro lavado na torneira ou mídia trocada","Pico 1 a 3 dias depois","Enxágue a mídia só em água retirada do aquário"],
 ["Comida demais","Sobras e água turva","Só o que comem em 2 minutos"],
 ["Animal morto","Pico repentino, sem mudança na rotina","Ache, retire e troque a água"],
 ["Peixes demais","Sobe um pouco entre as trocas","Menos peixes, filtro maior ou mais trocas"],
 ["Remédio","Pico depois de antibiótico","Teste todo dia durante o tratamento"],
 ["Falta de luz","Filtro parado por horas","Religue, teste em até 12 horas"],
 ["Cloramina na água da torneira","A própria torneira acusa amônia após o anticloro","Condicionador que também trate amônia"]) + """
<p>Se o aquário é novo, o caminho é terminar a <a href="{ciclo}">ciclagem</a>. Se a água também está esbranquiçada, veja <a href="{turva}">água turva</a>.</p>
<h2 id="nitrito">Como baixar amônia e nitrito ao mesmo tempo</h2>
<p>Os dois juntos indicam filtro ainda imaturo. A troca parcial reduz ambos. Continue trocando 25 a 50% sempre que a amônia passar de 0,5 ppm e não lave o filtro. O nitrito costuma demorar mais para zerar.</p>
<h2 id="produtos">Removedor de amônia funciona?</h2>
<ul><li><strong>Condicionador (como o Seachem Prime):</strong> segundo o fabricante, prende a amônia por 24 a 48 horas, mas não a retira. O teste pode continuar positivo.</li><li><strong>Zeólita:</strong> absorve amônia em água doce até saturar e precisa ser trocada. Não funciona bem em água salgada.</li><li><strong>Bactérias em frasco:</strong> o resultado varia.</li></ul>
<p>Nenhum deles substitui a troca de água nem a correção da causa.</p>
<h2 id="marinho">Amônia no aquário marinho</h2>
<p>A água marinha fica em pH 8,1 a 8,4, então a mesma leitura é mais perigosa. O caminho é o mesmo: troca parcial com água salgada já preparada, na mesma salinidade e temperatura, condicionador próprio para marinho e busca pelo animal morto.</p>
<h2 id="pronto">Quando está resolvido</h2>
<ul><li>Amônia zero por <strong>7 dias seguidos</strong>, com alimentação normal.</li><li>Nitrito zero, e nitrato subindo devagar.</li><li>Peixes comendo e respirando normalmente.</li></ul>
""",
 "faq": [
  ("Qual o nível seguro de amônia no aquário?", "0 ppm. Qualquer leitura indica que entra mais resíduo do que o filtro processa. O risco aumenta com o pH e a temperatura."),
  ("Como baixar a amônia rápido?", "Troque 50% da água por água sem cloro na mesma temperatura e use um condicionador que neutralize amônia. Teste de novo em uma hora e repita se preciso."),
  ("Quanto tempo a amônia leva para baixar?", "A troca reduz na hora. Em aquário maduro, costuma zerar em 1 a 3 dias depois de retirada a causa. Em aquário novo, pode levar de 2 a 6 semanas."),
  ("Quais são os sintomas de amônia alta nos peixes?", "Respiração na superfície, nadadeiras fechadas, peixe parado no fundo e brânquias vermelhas ou inflamadas. Teste a água na hora."),
  ("Carvão ativado remove amônia?", "Não de forma útil. Em água doce, a zeólita é a mídia que absorve amônia; quem resolve de vez são as bactérias do filtro.")],
 "method": "O exemplo usa as porcentagens da própria tabela. A química da amônia foi conferida na publicação FA031 da Universidade da Flórida. As faixas de ação em ppm são orientação prática nossa.",
 "refs": [UFAM, ("EPA: critérios de amônia para a vida aquática (em inglês)", "https://www.epa.gov/wqc/aquatic-life-criteria-ammonia")],
}

PETECA = {
 "path": "/guides/black-beard-algae/", "date": DATE,
 "keyword": "alga peteca",
 "crumb": "Alga peteca",
 "card": "Como eliminar com água oxigenada 10 volumes e evitar que volte.",
 "group": "basico", "tag": "🌿 Algas", "image": R + "algae-eater-fish-wikimedia-real.jpg",
 "title": "Alga peteca no aquário: causas e como eliminar de vez",
 "description": "Alga peteca: o que causa os tufos escuros, se faz mal aos peixes, a dose de água oxigenada 10 volumes por litro, quem come e como evitar que volte.",
 "h1": "Alga peteca: o que é, o que causa e como eliminar",
 "meta": ["🔬 Alga vermelha", "⚠️ CO₂ instável e pouco fluxo", "⏳ 2 a 4 semanas"],
 "toc": [("o-que-e","O que é"),("mal","Faz mal aos peixes?"),("causas","Causas"),("eliminar","Como eliminar"),("dose","Água oxigenada: dose"),("tronco","Em troncos e pedras"),("quem-come","Quem come"),("parecidas","Algas parecidas"),("evitar","Como evitar"),("faq","Perguntas frequentes")],
 "body": """
<p>A <strong>alga peteca</strong> forma tufos escuros, curtos e muito presos nas bordas das folhas, nos troncos e na saída do filtro. Para eliminar, aplique <strong>água oxigenada 10 volumes (3%)</strong> direto nos tufos com o filtro desligado e corrija a causa: <strong>CO₂ instável, pouco fluxo e matéria orgânica</strong>. Sem isso, ela volta em poucas semanas.</p>
<h2 id="o-que-e">O que é a alga peteca</h2>
<p>Apesar da cor preta, cinza ou verde-escura, ela é uma <strong>alga vermelha</strong>, associada ao gênero <em>Audouinella</em>. Em inglês, aparece como <em>black beard algae</em> ou BBA. Os tufos têm de 0,5 a 1,3 cm e lembram um pincel molhado. O teste é fácil: passe a unha. Se não sai, é bem provável que seja peteca.</p>
<h2 id="mal">Alga peteca faz mal para os peixes?</h2>
<p><strong>Não diretamente.</strong> Ela não é tóxica para os peixes. O prejuízo é para as plantas, porque os tufos cobrem as folhas e tiram luz. Também é um aviso de que a circulação, a limpeza ou o CO₂ precisam de ajuste.</p>
<h2 id="causas">O que causa</h2>
<ul><li><strong>CO₂ que oscila.</strong> Cilindro acabando, regulagem instável ou gás que só liga junto com a luz. Sem injeção, grandes variações de pH têm efeito parecido.</li><li><strong>Pouco fluxo.</strong> Ela começa nos cantos parados. Filtro entupido é um motivo frequente.</li><li><strong>Matéria orgânica.</strong> Sobras, folhas podres e fundo sujo.</li><li><strong>Luz por mais de 10 horas.</strong> Ajuda, mas raramente é a causa principal.</li><li><strong>Veio de carona</strong> em planta ou tronco.</li></ul>
<p>Baixar nitrato e fosfato, sozinho, não costuma resolver a peteca.</p>
<h2 id="eliminar">Como eliminar a alga peteca</h2>
<ol><li>Corte e jogue fora as folhas mais tomadas.</li><li>Tire o que for possível e escove fora do aquário.</li><li>Desligue o filtro e aplique o produto nos tufos restantes.</li><li>Repita em dias alternados por uma semana, uma área por vez.</li><li>No fim, troque 30% da água.</li><li>Limpe o filtro e ajuste a saída até todas as folhas se mexerem de leve.</li></ol>
<p>Ela fica <strong>avermelhada em 1 a 2 dias e branca em 3 a 4</strong>. Branca é sinal de que morreu, e aí camarões e peixes ajudam a limpar.</p>
<h2 id="dose">Água oxigenada: qual usar e quanto</h2>
""" + tb(["Método","Dose","Cuidado"],
 ["Aplicação local, dentro do aquário","Até 2,5 ml de água oxigenada 10 volumes para cada 10 litros, por dia; filtro desligado por 10 minutos","Não jogue sobre musgos e plantas delicadas"],
 ["Banho fora do aquário","1 parte de água oxigenada 10 volumes para 3 de água, de 3 a 5 minutos; enxágue","Bom para anúbia, samambaia-de-java, tronco e pedra"],
 ["Carbono líquido (glutaraldeído), local","Até 2 vezes a dose diária do rótulo","Valisnéria e rabo-de-raposa são sensíveis; use luvas"]) + """
<p><strong>Exemplo:</strong> em 60 litros reais, o limite do dia é 15 ml. Meça o volume na <a href="{calc}">calculadora de litros</a>, descontando pedras e areia.</p>
<div class="callout callout-warn"><strong>Confira o rótulo:</strong> use só a de <strong>10 volumes (3%)</strong>, sem perfume nem estabilizante cosmético. As de 20, 30 e 40 volumes são muito mais fortes. Não misture com carbono líquido nem com outro produto. Se os peixes respirarem rápido, ligue o filtro, aumente a aeração e troque parte da água.</div>
<h2 id="tronco">Peteca em troncos, pedras e equipamentos</h2>
<p>O que sai do aquário é mais fácil de tratar. Dê o banho acima, escove e enxágue bem. Pedra e plástico aceitam água sanitária sem perfume, 1 parte para 20 de água por 2 a 3 minutos, <strong>nunca junto com água oxigenada</strong>. Depois, enxágue muito, deixe de molho com bastante anticloro e só devolva quando não houver cheiro.</p>
<h2 id="quem-come">Peixe que come alga peteca</h2>
""" + tb(["Animal","Come?"],
 ["Comedor de algas siamês verdadeiro (<em>Crossocheilus</em>)","O mais confiável, sobretudo jovem e com pouca ração; cresce e precisa de grupo e espaço"],
 ["Camarão-amano","Belisca tufos já enfraquecidos"],
 ["Cascudo ancistrus jovem","De vez em quando"],
 ["Molinésia","Pode beliscar algas macias; não conte com ela para a peteca"],
 ["Limpa-vidro (<em>Otocinclus</em>)","Não: prefere a película macia"],
 ["Caramujo neritina","Limpa vidro e pedra, mas deixa os tufos"]) + """
<p>Todos preferem brotos novos. Não compre um peixe só para resolver a alga.</p>
<h2 id="parecidas">Algas parecidas</h2>
""" + tb(["Alga","Como é","Caminho"],
 ["Peteca","Tufo escuro e preso","CO₂ estável, fluxo, aplicação local"],
 ["Marrom (diatomácea)","Pó que sai com o dedo; aquário novo","Costuma passar em 6 a 8 semanas"],
 ["Cianobactéria","Manta azul-esverdeada, lisa, com cheiro de terra","Sifonar, melhorar o fluxo, 3 dias de escuro"],
 ["Filamentosa","Fios verdes e macios","Menos luz e retirada à mão"]) + """
<h2 id="evitar">Como evitar que volte</h2>
<ul><li>Luz por 7 a 8 horas, com temporizador.</li><li>CO₂ ligado cerca de 1 hora antes da luz, e estável, ou nenhum.</li><li>Filtro limpo e sem cantos parados.</li><li>Banho em toda planta nova.</li><li>Trocas menores e mais frequentes se o pH oscila.</li></ul>
<p>Vai começar outro aquário? Veja <a href="{montar}">como montar um aquário</a> já com o fluxo certo.</p>
""",
 "faq": [
  ("Alga peteca faz mal para os peixes?", "Não diretamente. Ela prejudica as plantas e indica CO₂ instável, pouco fluxo ou excesso de matéria orgânica."),
  ("Qual água oxigenada usar na alga peteca?", "A de 10 volumes, que é 3%, sem perfume. Use até 2,5 ml para cada 10 litros por dia, direto nos tufos e com o filtro desligado por 10 minutos."),
  ("Qual peixe come alga peteca?", "O comedor de algas siamês verdadeiro é o mais confiável, principalmente quando jovem. O camarão-amano ajuda com tufos enfraquecidos."),
  ("Quanto tempo leva para a alga peteca morrer?", "Os tufos tratados ficam avermelhados em 1 a 2 dias e brancos em 3 a 4. Limpar o aquário inteiro costuma levar de 2 a 4 semanas."),
  ("Por que a alga peteca sempre volta?", "Porque a causa continua. Verifique a estabilidade do CO₂, o fluxo nos cantos e a limpeza do filtro.")],
 "method": "As doses foram convertidas do nosso guia em inglês (1 ml de peróxido a 3% por galão) e arredondadas para baixo. São práticas de aquaristas, não um protocolo veterinário. Teste em uma área pequena primeiro.",
 "refs": [("Wikipédia: Audouinella (em inglês)", "https://en.wikipedia.org/wiki/Audouinella")],
}

FINROT = {
 "path": "/guides/fin-rot-treatment/", "date": DATE,
 "keyword": "podridão das nadadeiras",
 "crumb": "Podridão das nadadeiras",
 "card": "Plano de 14 dias, quando usar remédio e quanto a nadadeira demora a crescer.",
 "group": "basico", "tag": "🩺 Doenças", "image": R + "betta-fish-wikimedia-real.jpg",
 "title": "Podridão das nadadeiras: tratamento dia a dia e remédio",
 "description": "Podridão das nadadeiras no betta e em outros peixes: como reconhecer, plano de 14 dias, quando usar remédio e quanto tempo a nadadeira leva para crescer.",
 "h1": "Podridão das nadadeiras: como tratar",
 "meta": ["🧪 Primeiro, a água", "📸 Foto no dia 0, 3 e 7", "💊 Remédio só se avançar"],
 "toc": [("reconhecer","Como reconhecer"),("urgente","Quando é urgente"),("plano","Plano de 14 dias"),("remedio","Qual remédio"),("sal","E o sal?"),("betta","No betta"),("crescer","Quanto tempo para crescer"),("parar","Quando parar"),("faq","Perguntas frequentes")],
 "body": """
<p>A <strong>podridão das nadadeiras</strong> (<em>fin rot</em>) é uma infecção bacteriana que desfia e encurta as nadadeiras. O tratamento começa pela <strong>água</strong>: teste, troque de 30 a 50% e corrija a causa. Casos leves costumam parar de avançar em cerca de uma semana. Remédio é para os que continuam piorando.</p>
<p>As bactérias envolvidas, como <em>Aeromonas</em> e <em>Pseudomonas</em>, são comuns em aquários. Elas causam doença quando o peixe está enfraquecido por água ruim, lotação, frio ou ferimentos.</p>
<h2 id="reconhecer">Como reconhecer</h2>
""" + tb(["O que você vê","O que costuma ser"],
 ["Borda irregular que encurta dia após dia, com contorno branco, preto ou vermelho","Podridão das nadadeiras"],
 ["Corte limpo que surgiu de repente","Rasgo em enfeite, rede ou briga"],
 ["Mordidas em peixe de cauda longa que vive com outros","Vizinho mordedor"],
 ["Borda fina e transparente que não encurta mais","Nadadeira nova crescendo"]) + """
<h2 id="urgente">Quando é urgente</h2>
<div class="callout callout-warn"><strong>Não espere uma semana se:</strong> a lesão chegou à base da nadadeira ou ao corpo, há riscos vermelhos ou feridas, aparece uma camada branca ou cinza na boca, nas brânquias ou no dorso, ou vários peixes adoeceram juntos. Pode ser columnariose ou infecção generalizada, que mata em poucos dias. Procure um veterinário que atenda peixes.</div>
<h2 id="plano">Tratamento dia a dia</h2>
""" + tb(["Dia","O que fazer","O que esperar"],
 ["0","Teste amônia, nitrito e nitrato. Fotografe de lado. Troque 30 a 50% da água. Procure a causa.","Borda desfiada"],
 ["1 e 2","Troque 25 a 50% por dia se houver amônia ou nitrito; se não, em dias alternados. Pouca comida.","Ainda sem mudança"],
 ["3","Compare com a foto. Avançou claramente, ou surgiu ferida? Comece o antibacteriano.","Nos casos leves, a borda parou"],
 ["4 a 6","Continue as trocas. Se medicar, siga a bula em aquário hospital.","O contorno escuro começa a sumir"],
 ["7","Continua avançando com água limpa? É hora do remédio.","Borda fina e clara é cicatrização"],
 ["14","Termine o remédio. Volte à rotina se nada avançou por uma semana.","Crescimento lento"]) + """
<p>Se o teste acusar amônia, siga também <a href="{amonia}">como baixar a amônia do aquário</a>.</p>
<h2 id="remedio">Qual remédio usar</h2>
<p>Procure um produto <strong>antibacteriano para peixes ornamentais</strong>; antifúngico ou remédio para íctio não trata a causa. No caso de antibióticos, peça orientação a um médico-veterinário. Os cuidados que evitam os erros mais comuns:</p>
<ul><li><strong>Aquário hospital.</strong> O antibiótico na água pode matar as bactérias do filtro.</li><li><strong>Um remédio por vez,</strong> pelo tempo completo da bula, mesmo que melhore antes.</li><li><strong>Não troque de produto a cada dois dias.</strong> Isso favorece resistência.</li><li><strong>Retire o carvão ativado,</strong> que absorve o medicamento.</li><li><strong>Não use antibiótico humano por conta própria.</strong></li></ul>
<h2 id="sal">Sal cura podridão das nadadeiras?</h2>
<p>Não. O sal pode dar suporte a espécies que o toleram, mas não substitui água limpa nem o antibacteriano quando ele é necessário. Plantas e peixes de couro, como coridoras, podem sofrer com ele.</p>
<h2 id="betta">Podridão das nadadeiras no betta</h2>
<p>O betta de cauda longa é um paciente frequente: a nadadeira rasga com facilidade, e muitos vivem em pouca água, sem aquecedor. Mantenha de <strong>24 a 27 °C</strong> (veja a <a href="{bettatemp}">temperatura ideal</a>), pelo menos 20 litros, fluxo suave e nada pontudo. Alguns bettas mordem a própria cauda. Nesse caso, a falha aparece de um dia para o outro, e a solução é reduzir estresse e correnteza.</p>
<h2 id="crescer">Quanto tempo a nadadeira leva para crescer</h2>
""" + tb(["Dano","Para de avançar","Cresce em"],
 ["Só a borda","Cerca de 1 semana","2 a 4 semanas"],
 ["Um terço ou mais","1 a 2 semanas, muitas vezes com remédio","1 a 3 meses; a forma pode mudar"],
 ["Até a base","Precisa de antibacteriano","Meses; pode não voltar por completo"]) + """
<h2 id="parar">Quando parar o tratamento</h2>
<ul><li>O remédio foi usado até o fim.</li><li>A borda não avançou por uma semana, comparando as fotos.</li><li>Há tecido novo.</li><li>Amônia e nitrito em zero.</li></ul>
<p>Se ela sempre volta, o problema está no aquário. Revise litros, lotação e trocas de água.</p>
""",
 "faq": [
  ("Podridão das nadadeiras tem cura?", "Tem. Casos leves costumam parar com água limpa e a causa corrigida. Os que avançam precisam de antibacteriano, de preferência com orientação veterinária."),
  ("Podridão das nadadeiras é contagiosa?", "As bactérias já existem na maioria dos aquários. Se vários peixes adoecem ao mesmo tempo, a causa provável é a água ou uma infecção mais séria."),
  ("Quanto tempo leva o tratamento?", "O avanço costuma parar em cerca de uma semana. O crescimento da nadadeira leva de semanas a meses."),
  ("Como saber se a nadadeira está crescendo?", "Aparece uma borda fina, transparente ou esbranquiçada, e o comprimento para de diminuir. Fungo parece algodão."),
  ("Pode deixar o betta doente no mesmo aquário?", "Para as trocas de água, sim. Se for usar antibiótico, prefira um aquário hospital, para não matar as bactérias do filtro.")],
 "method": "O papel da água e do estresse e as regras de uso de antibióticos vêm do Manual Merck e da publicação FA084 da Universidade da Flórida. O plano por dia e os prazos de crescimento são um resumo prático nosso. Não testamos tratamentos, e esta página não substitui um veterinário.",
 "refs": [MERCKB, UFAB],
}

GUPPY = {
 "path": "/guides/guppy-fish-care/", "date": DATE,
 "keyword": "lebiste peixe",
 "crumb": "Lebiste (guppy)",
 "card": "Litros, pH, temperatura, machos por fêmea e o que fazer com os filhotes.",
 "group": "viviparos", "tag": "🌈 Vivíparos", "image": R + "guppy-wikimedia-real.jpg",
 "title": "Lebiste (guppy): cuidados, tamanho, pH, temperatura e cria",
 "description": "Peixe lebiste, ou guppy: aquário de 40 litros, 22 a 28 °C, pH 6,8 a 7,8, tamanho, alimentação, macho e fêmea, gravidez e cuidados com os filhotes.",
 "h1": "Peixe lebiste (guppy): como cuidar",
 "meta": ["📏 40 litros ou mais", "🌡️ 22 a 28 °C", "🧪 pH 6,8 a 7,8"],
 "toc": [("ficha","Ficha do lebiste"),("nome","Lebiste, guppy ou barrigudinho"),("litros","Quantos por aquário"),("agua","pH, dureza e temperatura"),("montagem","Filtro e plantas"),("comida","Alimentação"),("sexo","Macho e fêmea"),("gravida","Fêmea grávida"),("filhotes","Filhotes"),("companhia","Companheiros"),("faq","Perguntas frequentes")],
 "body": """
<p>O <strong>lebiste</strong>, também chamado de <strong>guppy</strong> (<em>Poecilia reticulata</em>), é um peixe pequeno, pacífico e colorido, bom para iniciantes <strong>depois que o aquário ciclou</strong>. Mantenha um grupo em <strong>40 litros ou mais</strong>, com água de <strong>22 a 28 °C</strong> e pH de <strong>6,8 a 7,8</strong>. E prepare-se: machos e fêmeas juntos significam filhotes.</p>
<h2 id="ficha">Ficha do peixe lebiste</h2>
""" + tb(["Item","Referência"],
 ["Tamanho","Macho: 4 a 5 cm; fêmea: 5 a 6 cm"],
 ["Tempo de vida","Cerca de 2 a 3 anos"],
 ["Aquário","40 litros para um grupo pequeno; 75 litros para machos e fêmeas"],
 ["Temperatura","22 a 28 °C; 24 a 26 °C é um bom ponto de partida"],
 ["pH","6,8 a 7,8"],
 ["Dureza","Média a alta"],
 ["Alimentação","Onívoro"],
 ["Temperamento","Pacífico e ativo"],
 ["Reprodução","Vivíparo: os filhotes já nascem nadando"]) + """
<h2 id="nome">Lebiste, guppy ou barrigudinho?</h2>
<p>Lebiste e guppy são o mesmo peixe. “Barrigudinho” é um nome popular usado para o lebiste e também para outros peixes pequenos da mesma família. O <strong>guppy endler</strong> é um parente próximo, menor, que cruza com o lebiste. Se quiser manter as linhagens, não misture os dois.</p>
<h2 id="litros">Quantos lebistes por aquário</h2>
<p>Use 40 litros para um grupo pequeno e 75 litros se for misturar os sexos. Prefira o aquário comprido. Para reduzir a perseguição, mantenha <strong>1 macho para 2 ou 3 fêmeas</strong>. Se não quer filhotes, monte um grupo só de machos, com plantas e espaço, e observe brigas. Confira as medidas na <a href="{calc}">calculadora de litros</a>.</p>
<h2 id="agua">pH, dureza e temperatura</h2>
<p>O lebiste vai melhor em água com minerais. Se a da sua torneira é muito mole e ácida, meça dureza e pH antes de comprar. Evite corrigir o pH aos saltos: estável é melhor do que perfeito. <strong>Amônia e nitrito devem ser zero.</strong></p>
<p>Não é preciso colocar sal por rotina. Ele atrapalha plantas e vizinhos e esconde problemas de manutenção.</p>
<h2 id="montagem">Filtro, plantas e tampa</h2>
<ul><li><strong>Filtro de esponja</strong> ou entrada protegida com esponja, para não sugar filhotes.</li><li><strong>Fluxo suave</strong> por causa das caudas grandes.</li><li><strong>Plantas:</strong> musgo-de-java, elódea e flutuantes dão abrigo às fêmeas e aos filhotes.</li><li><strong>Tampa,</strong> porque ele salta.</li><li><strong>Ciclagem completa</strong> antes dos peixes. Veja <a href="{montar}">como montar um aquário</a>.</li></ul>
<h2 id="comida">O que o lebiste come</h2>
<p>Ração em flocos finos ou micro grãos para peixes tropicais pequenos, <strong>uma ou duas vezes por dia</strong>, no que o grupo come em cerca de um minuto. Varie com artêmia, dáfnia e alimento com spirulina. A boca é pequena, então esfarele os flocos.</p>
<h2 id="sexo">Lebiste macho e fêmea</h2>
""" + tb(["","Macho","Fêmea"],
 ["Corpo","Menor e fino","Maior e arredondado"],
 ["Cor","Intensa, com cauda grande","Mais discreta"],
 ["Nadadeira anal","Fina, em forma de bastão (gonopódio)","Em leque"],
 ["Mancha escura perto da anal","Não","Sim, a mancha gravídica"]) + """
<h2 id="gravida">Como saber se a fêmea está grávida</h2>
<p>A barriga cresce, fica mais quadrada de perfil, e a mancha perto da nadadeira anal escurece. Em água morna e com boa comida, ela pode parir <strong>cerca de uma vez por mês</strong>. A fêmea guarda esperma: mesmo separada do macho, pode ter várias ninhadas.</p>
<h2 id="filhotes">Como cuidar dos filhotes de lebiste</h2>
<ol><li>Deixe muito musgo e plantas flutuantes, porque os adultos comem os filhotes.</li><li>Para salvar mais, use outro aquário já ciclado, com filtro de esponja.</li><li>Alimente de 3 a 5 vezes por dia, com porções minúsculas de ração em pó ou náuplios de artêmia.</li><li>Troque pouca água com frequência.</li><li>Separe por sexo assim que der para distinguir.</li></ol>
<div class="callout callout-warn"><strong>Não solte lebistes em rios, lagos ou bueiros.</strong> Eles se multiplicam rápido e já invadiram muitos ambientes fora da área original. Combine antes com uma loja ou com outros aquaristas para onde vão os filhotes.</div>
<h2 id="companhia">Peixes que combinam</h2>
<p>Funcionam bem peixes pequenos, calmos e que gostem de água parecida, como coridoras, <a href="{molly}">molinésias</a> e <a href="{espada}">espadas</a>, estes dois em aquário maior. Evite barbos mordedores e ciclídeos. O <a href="{betta}">betta</a> costuma confundir a cauda do lebiste com a de um rival, e não é uma boa aposta.</p>
""",
 "faq": [
  ("Qual o tamanho do peixe lebiste?", "O macho fica com 4 a 5 cm e a fêmea com 5 a 6 cm, em média."),
  ("Qual o pH ideal para lebiste?", "De 6,8 a 7,8, com dureza média a alta. A estabilidade vale mais do que um número exato."),
  ("Qual a temperatura ideal para lebiste?", "De 22 a 28 °C. Entre 24 e 26 °C é um bom ponto de partida."),
  ("Quantos lebistes cabem em 40 litros?", "Um grupo pequeno. Não há um número fixo, porque filtro, manutenção e filhotes mudam a conta. Para machos e fêmeas, prefira 75 litros."),
  ("Lebiste pode ficar com betta?", "É arriscado. A cauda colorida do macho pode provocar o betta, e as duas espécies preferem águas um pouco diferentes.")],
 "method": "Adaptamos o nosso guia em inglês, que compara fichas com mínimos diferentes. Os 40 litros são uma escolha prática nossa. Tamanhos e volumes foram convertidos e arredondados.",
 "refs": [("PetMD: Guppy Fish Care Sheet (em inglês)", "https://www.petmd.com/fish/guppy-fish-care-sheet"), ("Aquarium Co-Op: Guppy Care Guide (em inglês)", "https://www.aquariumcoop.com/blogs/aquarium/guppy-care-guide")],
}

KOI = {
 "path": "/guides/koi-fish-care/", "date": DATE,
 "keyword": "carpa koi",
 "crumb": "Carpa koi: como cuidar",
 "card": "Tamanho, litros por peixe, aquário ou lago, variedades e rotina.",
 "group": "lago", "tag": "🎏 Carpa koi", "image": R + "koi-fish-wikimedia-real.jpg",
 "title": "Carpa koi: como cuidar, tamanho, lago e variedades",
 "description": "Carpa koi: quanto cresce, quantos litros precisa, se pode viver em aquário, alimentação, principais variedades e a rotina de cuidados no lago.",
 "h1": "Carpa koi: cuidados, tamanho e lago ideal",
 "meta": ["📏 60 a 90 cm adulta", "🏞️ 1.900 litros por peixe", "⏳ 25 a 35 anos, bem cuidada"],
 "toc": [("ficha","Ficha da carpa koi"),("tamanho","Quanto cresce"),("aquario","Pode viver em aquário?"),("lago","Litros e profundidade"),("agua","Água, filtro e oxigênio"),("comida","Alimentação"),("variedades","Variedades"),("companhia","Com quem vive"),("rotina","Rotina"),("custo","O que pesa no preço"),("doente","Sinais de doença"),("faq","Perguntas frequentes")],
 "body": """
<p>A <strong>carpa koi</strong> (nishikigoi) é uma carpa ornamental selecionada no Japão. Adulta, mede de <strong>60 a 90 cm</strong> e vive décadas. Por isso, cuidar de carpa é cuidar de um <strong>lago</strong>: planeje <strong>1.900 litros por peixe</strong>, filtro forte, oxigênio dia e noite e pelo menos 90 cm de profundidade.</p>
<h2 id="ficha">Ficha da carpa koi</h2>
""" + tb(["Item","Referência"],
 ["Tamanho adulto","60 a 90 cm"],
 ["Volume","1.900 litros por peixe como meta; 950 litros é o mínimo absoluto"],
 ["Menor lago permanente","Cerca de 3.800 litros"],
 ["Profundidade","90 cm no mínimo; 1,20 m é melhor"],
 ["Amônia e nitrito","Sempre zero"],
 ["Oxigênio","Acima de 6 mg/L"],
 ["Grupo","Sociável; não crie sozinha"],
 ["Tempo de vida","25 a 35 anos, bem cuidada"]) + """
<h2 id="tamanho">Tamanho da carpa koi</h2>
<p>O filhote da loja tem de 8 a 12 cm e engana. Com espaço, água limpa e comida, a maior parte do crescimento acontece nos primeiros anos. Um lago pequeno não “ajusta” o peixe com saúde: ele atrapalha o crescimento e adoece mais. Sobre a idade, veja <a href="{koilife}">quanto tempo vive uma carpa koi</a>.</p>
<h2 id="aquario">Carpa koi pode viver em aquário?</h2>
<p><strong>Só enquanto é pequena.</strong> Um filhote de até 15 cm pode passar um tempo em cerca de 110 litros, com filtro bem dimensionado e tampa. A partir daí, a necessidade sobe depressa, e nenhum aquário doméstico comum comporta uma adulta. Tenha o lago planejado antes de comprar o peixe.</p>
<h2 id="lago">Quantos litros e que profundidade</h2>
""" + tb(["Lago","Carpas adultas"],
 ["Menos de 1.900 litros","Nenhuma de forma permanente"],
 ["3.800 litros","2 a 4"],
 ["7.500 litros","4 a 8"],
 ["13.000 litros","7 a 14"]) + """
<p>Na dúvida, coloque menos. O projeto completo, com manta, bomba e ordem de construção, está em <a href="{koilago}">lago para carpas: como fazer</a>.</p>
<h2 id="agua">Água, filtro e oxigênio</h2>
<ul><li><strong>Filtro mecânico e biológico,</strong> porque a carpa suja muito. Todo o volume deve passar por ele a cada 1 ou 2 horas.</li><li><strong>Aeração 24 horas.</strong> Água quente guarda menos oxigênio, e a madrugada é a hora crítica.</li><li><strong>Testes semanais</strong> de amônia, nitrito, nitrato, pH e KH.</li><li><strong>Trocas de 10 a 25%</strong> a cada 2 a 4 semanas, com anticloro para o volume reposto.</li></ul>
<h2 id="comida">Alimentação</h2>
<p>Alimente conforme a temperatura da <strong>água</strong>: de 2 a 4 vezes por dia acima de 18 °C, menos no frio e nada abaixo de 10 °C. A tabela completa e a escolha da ração estão em <a href="{koifood}">alimentação da carpa koi</a>.</p>
<h2 id="variedades">Principais variedades</h2>
""" + tb(["Variedade","Aparência"],
 ["Kohaku","Branca com manchas vermelhas"],
 ["Taisho Sanke","Branca com vermelho e pequenas marcas pretas"],
 ["Showa","Base preta com vermelho e branco"],
 ["Asagi","Dorso azulado em rede e laterais avermelhadas; é a “carpa azul” clássica"],
 ["Ogon","Uma cor só, metálica"],
 ["Tancho","Branca com uma única mancha vermelha na cabeça"]) + """
<h2 id="companhia">Com quem a carpa vive</h2>
<p>O melhor grupo é de outras carpas, com pelo menos 4 ou 5 se o volume permitir. O <a href="{kinguio}">kinguio</a> de corpo alongado, como o cometa, pode conviver em um lago grande. Evite os de corpo redondo, que perdem a disputa por comida. Faça <strong>quarentena de 4 a 6 semanas</strong> com todo peixe novo.</p>
<h2 id="rotina">Rotina de cuidados</h2>
""" + tb(["Quando","O que fazer"],
 ["Todo dia","Observar nado e apetite; conferir bomba e aeração"],
 ["Toda semana","Testar a água; limpar o pré-filtro com água do lago"],
 ["No calor","Reforçar a aeração antes dos dias mais quentes"],
 ["No frio","Reduzir a comida conforme o termômetro"]) + """
<h2 id="custo">O que faz o preço variar</h2>
<p>Linhagem, tamanho, desenho e origem. Um filhote nacional comum custa muito menos do que uma carpa japonesa selecionada, e os valores recordes são de peixes de competição. O gasto maior costuma ser o lago, com filtro e energia o ano inteiro.</p>
<h2 id="doente">Sinais de que algo está errado</h2>
<ul><li>Boca na superfície ou todas perto da cascata: <strong>falta de oxigênio</strong>, aja na hora.</li><li>Raspar o corpo no fundo.</li><li>Isolar-se do grupo.</li><li>Feridas, manchas vermelhas ou nadadeiras fechadas.</li></ul>
<p>Teste amônia e nitrito primeiro. Se algum aparecer, veja <a href="{amonia}">como baixar a amônia</a>.</p>
<div class="callout callout-warn"><strong>Nunca solte carpas em rios ou represas.</strong> A carpa é uma espécie exótica no Brasil, revira o fundo e pode levar doenças. Faça uma barreira que impeça a fuga do lago em dias de chuva forte.</div>
""",
 "faq": [
  ("Quantos litros precisa uma carpa koi?", "Planeje 1.900 litros por carpa adulta, com um mínimo absoluto de 950, e nunca menos de 3.800 litros no lago."),
  ("Carpa koi pode ser criada em aquário?", "Só quando jovem, por um tempo. A adulta chega a 60 cm ou mais e precisa de lago."),
  ("Qual o tamanho máximo da carpa koi?", "Em geral de 60 a 90 cm. O resultado depende de genética, espaço, água e alimentação."),
  ("Pode ter só uma carpa koi?", "Não é o ideal, porque ela é sociável. Se o volume permitir, mantenha 4 ou 5."),
  ("Carpa koi precisa de bomba ligada o dia todo?", "Sim. Filtro e aeração funcionam 24 horas por dia. À noite o oxigênio cai, e uma bomba parada pode matar os peixes.")],
 "method": "Adaptamos os nossos guias em inglês. Quando eles trazem regras de lotação diferentes, usamos a mais conservadora, de 1.900 litros por peixe. O conteúdo não substitui um veterinário.",
 "refs": [],
}

LAGO = {
 "path": "/guides/koi-fish-care/pond-setup/", "date": DATE,
 "keyword": "lago para carpas",
 "crumb": "Lago para carpas: como fazer",
 "card": "Tamanho, profundidade, manta, bomba e a ordem certa da obra.",
 "group": "lago", "tag": "🎏 Carpa koi", "image": R + "koi-fish-wikimedia-real.jpg",
 "title": "Lago para carpas: como fazer, tamanho e profundidade",
 "description": "Como fazer um lago para carpas em casa: litros por peixe, profundidade de 90 cm a 1,20 m, manta, bomba, filtro, conta do volume e os 8 passos da obra.",
 "h1": "Lago para carpas: como fazer em casa",
 "meta": ["💧 1.900 litros por carpa", "📏 90 cm a 1,20 m", "🔄 Volume filtrado em 1 a 2 horas"],
 "toc": [("tamanho","Tamanho"),("volume","Conta do volume"),("fundo","Profundidade"),("passos","Passo a passo"),("material","Manta ou concreto"),("filtro","Bomba e filtro"),("ar","Oxigênio"),("predador","Garças e gatos"),("pequeno","Lago pequeno"),("gasto","Onde vai o dinheiro"),("faq","Perguntas frequentes")],
 "body": """
<p>Um <strong>lago para carpas</strong> precisa de pelo menos <strong>3.800 litros</strong>, <strong>90 cm de profundidade</strong> e um filtro que passe toda a água a cada 1 ou 2 horas. Calcule <strong>1.900 litros por carpa adulta</strong>, e não pelo filhote que você vai comprar: ela chega a 60 a 90 cm.</p>
<h2 id="tamanho">Tamanho do lago para carpas</h2>
""" + tb(["Volume","Carpas adultas","Observação"],
 ["Menos de 1.900 litros","Nenhuma","Só para kinguios ou filhotes de passagem"],
 ["3.800 litros","2 a 4","Lago inicial; exige boa filtragem"],
 ["7.500 litros","4 a 8","Confortável para começar"],
 ["13.000 litros","7 a 14","Temperatura mais estável"],
 ["19.000 litros ou mais","10 a 20","Permite carpas muito grandes"]) + """
<p>O primeiro número segue a meta de 1.900 litros por peixe; o segundo, o mínimo de 950, só com filtro forte e aeração constante.</p>
<h2 id="volume">Como calcular os litros</h2>
<p>Em metros: <strong>comprimento × largura × profundidade média × 1.000</strong>.</p>
<p><strong>Exemplo:</strong> 3 m × 2 m × 1,2 m = 7,2 m³, ou <strong>7.200 litros</strong>. Pela meta, são 3 carpas; pelo mínimo, 7. Lago oval ou irregular tem menos água do que essa conta indica, então desconte.</p>
<h2 id="fundo">Profundidade ideal</h2>
""" + tb(["Profundidade","Avaliação"],
 ["Menos de 60 cm","Inadequada: esquenta demais e a garça entra andando"],
 ["60 a 90 cm","No limite, só com tela"],
 ["90 cm a 1,20 m","Boa"],
 ["1,20 a 1,80 m","Ótima para carpas grandes"]) + """
<p>Em boa parte do Brasil, o problema é o <strong>calor</strong>, e não o gelo. A água funda esquenta mais devagar. Faça paredes quase verticais e evite prateleiras rasas e largas.</p>
<div class="callout callout-warn"><strong>Crianças em casa?</strong> Um lago desse tamanho traz risco de afogamento. Instale cerca com portão ou grade resistente antes de encher. A parte elétrica externa pede eletricista, aterramento e dispositivo DR.</div>
<h2 id="passos">Como fazer um lago para carpas: passo a passo</h2>
<ol><li><strong>Escolha o lugar.</strong> Meia-sombra, longe de árvores que soltam folhas e de onde a chuva carregue adubo ou veneno para a água. Confira tubulações enterradas.</li><li><strong>Escave</strong> primeiro a parte funda, com leve caída até o ralo de fundo.</li><li><strong>Passe a tubulação</strong> antes de revestir. Use canos largos, para a bomba não perder força.</li><li><strong>Proteja e revista:</strong> manta geotêxtil embaixo, geomembrana em cima.</li><li><strong>Monte o filtro e a aeração.</strong></li><li><strong>Encha e aplique anticloro</strong> no volume inteiro.</li><li><strong>Cicle por 4 a 6 semanas,</strong> até amônia e nitrito ficarem em zero. O princípio é o mesmo da <a href="{ciclo}">ciclagem de aquário</a>.</li><li><strong>Coloque 2 ou 3 carpas,</strong> espere três semanas, teste e só então aumente. Peixe novo passa antes por quarentena.</li></ol>
<p>A pressa entre os passos 6 e 8 é o que mais mata carpas em lago novo.</p>
<h2 id="material">Manta, concreto ou caixa-d'água?</h2>
""" + tb(["Opção","Vantagem","Cuidado"],
 ["Geomembrana de EPDM","Flexível e pode ser remendada","Precisa da proteção embaixo"],
 ["Concreto ou alvenaria","Durável, com paredes retas","Impermeabilizante próprio para lago; cimento cru eleva o pH acima de 9"],
 ["Caixa-d'água ou tanque pronto","Rápido, serve para quarentena e filhotes","Quase sempre pequeno para adultas"]) + """
<h2 id="filtro">Bomba e filtro</h2>
<ul><li><strong>Vazão real:</strong> para 7.500 litros, de 3.750 a 7.500 litros por hora <strong>na altura de trabalho</strong>, e não no número da caixa. Consulte a curva da bomba.</li><li><strong>Etapa mecânica primeiro:</strong> decantador, tela ou escovas retiram a sujeira grossa.</li><li><strong>Etapa biológica depois:</strong> mídias móveis, bioballs ou mantas.</li><li><strong>Ralo de fundo:</strong> instale já na obra, porque depois sai caro.</li><li><strong>UV:</strong> cerca de 10 W para cada 3.800 litros controla a água verde. Não substitui o filtro.</li></ul>
<h2 id="ar">Oxigênio, sobretudo no verão</h2>
<p>Mantenha acima de <strong>6 mg/L</strong>. Água quente guarda menos oxigênio, e algas e plantas também o consomem à noite. O pior momento é perto do amanhecer. Use compressor com difusor <strong>24 horas por dia</strong> e, se puder, tenha uma reserva para falta de energia. Carpas amontoadas na cascata ou de boca na superfície indicam emergência.</p>
<h2 id="predador">Garças, gatos e outros visitantes</h2>
<p>Profundidade e bordas íngremes ajudam, mas a <strong>tela</strong> é o que mais protege. Um abrigo no fundo dá às carpas para onde fugir.</p>
<h2 id="pequeno">Lago pequeno ou caseiro: o que dá para criar</h2>
<p>Com menos de 1.900 litros, não crie carpa de forma permanente. <a href="{kinguio}">Kinguios</a> de corpo alongado são uma alternativa melhor, com volume e filtro adequados a eles. Todo lago, de qualquer tamanho, precisa de peixes ou água em movimento para não virar criadouro de mosquito.</p>
<h2 id="gasto">Onde vai o dinheiro</h2>
<p>Os itens que mais pesam são filtro, escavação e revestimento. Depois vêm bomba, aeração, UV e tubulação. Some a <strong>conta de luz</strong>: bomba e compressor nunca desligam. Peça orçamento local, porque os preços mudam muito por região.</p>
<p>Lago pronto? Veja os <a href="{koihub}">cuidados com a carpa koi</a> e a <a href="{koifood}">alimentação por temperatura</a>.</p>
""",
 "faq": [
  ("Qual o tamanho ideal de um lago para carpas?", "A partir de 3.800 litros para 2 a 4 carpas. Calcule 1.900 litros por peixe adulto."),
  ("Qual a profundidade de um lago para carpas?", "No mínimo 90 cm. De 1,20 m em diante, a temperatura fica mais estável e as aves têm mais dificuldade."),
  ("Pode criar carpa em lago pequeno?", "Só filhotes, por pouco tempo. Abaixo de 1.900 litros, prefira kinguios."),
  ("Quantas carpas cabem em 5.000 litros?", "Duas pela meta de 1.900 litros por peixe. Até 5 pelo mínimo absoluto, com filtro forte e aeração constante."),
  ("Lago de carpa precisa de filtro?", "Precisa. A carpa produz muito resíduo, e sem filtro biológico a amônia sobe. A bomba fica ligada 24 horas.")],
 "method": "Medidas e lotação foram convertidas de galões e pés no nosso guia em inglês e arredondadas. As observações sobre calor, segurança e mosquitos são uma adaptação nossa para o Brasil. Para obra e elétrica, consulte um profissional.",
 "refs": [],
}
PAGES = [SETUP, AMONIA, PETECA, FINROT, GUPPY, KOI, LAGO]
