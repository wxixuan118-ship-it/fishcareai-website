"""pt-BR volume calculator: 'calculadora de litros aquário'. Metric only."""
def br(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
MEDIDAS = [(30,20,20),(40,20,30),(50,30,30),(60,30,35),(60,40,40),(70,40,40),(80,40,40),(100,40,40),(100,40,50),(100,50,50),(120,50,50),(150,50,60)]
def _rows():
    out=[]
    for c,l,a in MEDIDAS:
        v=c*l*a/1000; u=c*l*(a-4)/1000*0.9   # 4 cm below the rim, 10% displacement
        out.append(f"<tr><td>{c} × {l} × {a} cm</td><td>{br(v)} L</td><td>cerca de {br(u)} L</td></tr>")
    return "".join(out)
CALC = {
 "path": "/tools/aquarium-size-calculator/",
 "kind": "tool",
 "keyword": "calculadora de litros aquário",
 "crumb": "Calculadora de litros do aquário",
 "tag": "📐 Ferramenta grátis",
 "title": "Calculadora de litros do aquário: volume real em litros",
 "description": "Calcule quantos litros tem o seu aquário pelas medidas em cm. Veja o volume total, os litros úteis com substrato, o peso da água e a TPA de 30%.",
 "h1": "Calculadora de litros do aquário",
 "lede": "Digite as medidas internas em centímetros e veja quantos litros o aquário tem no papel e quantos litros de água ele segura de verdade.",
 "meta": ["📏 Medidas em cm", "💧 Litros totais e úteis", "⚖️ Peso da água"],
 "image": "/assets/encyclopedia/real/neon-tetra-wikimedia-real.jpg",
 "toc": [("calculadora","Calculadora"),("como","Como calcular"),("exemplo","Exemplo pronto"),("tabela","Tabela de medidas"),("uteis","Litros úteis"),("peixes","Quantos peixes cabem"),("faq","Perguntas frequentes")],
 "body": """
<h2 id="calculadora">Quantos litros tem o meu aquário?</h2>
<div class="calc-box">
<div class="calc-grid">
<div><label for="v-f">Formato</label><select id="v-f"><option value="r">Retangular</option><option value="c">Cubo</option><option value="v">Cilindro em pé</option></select></div>
<div id="b-c"><label for="v-c" id="l-c">Comprimento interno (cm)</label><input type="number" id="v-c" inputmode="decimal" min="1" value="100"></div>
<div id="b-l"><label for="v-l">Largura interna (cm)</label><input type="number" id="v-l" inputmode="decimal" min="1" value="40"></div>
<div id="b-a"><label for="v-a">Altura interna (cm)</label><input type="number" id="v-a" inputmode="decimal" min="1" value="50"></div>
<div><label for="v-n">Altura da água (cm), opcional</label><input type="number" id="v-n" inputmode="decimal" min="1" placeholder="até a borda"><p class="calc-note">Em geral, de 3 a 5 cm abaixo da borda.</p></div>
<div><label for="v-d">Substrato e decoração</label><select id="v-d"><option value="0">Nada (0%)</option><option value="10" selected>Aquário comum (10%)</option><option value="15">Plantado (15%)</option><option value="20">Muitas pedras e troncos (20%)</option></select></div>
</div>
<button type="button" class="calc-btn" id="v-go">Calcular litros</button>
<div class="calc-out" id="v-out" aria-live="polite" hidden></div>
</div>

<h2 id="como">Como calcular os litros de um aquário</h2>
<p><strong>Litros = comprimento × largura × altura ÷ 1.000</strong>, com todas as medidas em centímetros. Isso funciona porque 1 litro é igual a 1.000 cm³.</p>
<ol>
<li><strong>Meça por dentro do vidro.</strong> As medidas externas incluem a espessura dos vidros e aumentam o resultado.</li>
<li><strong>Use a altura da água</strong>, não a do vidro. Quase ninguém enche até a borda.</li>
<li><strong>Desconte substrato e decoração:</strong> 10% em um aquário comum e de 15 a 20% em um plantado ou com muitas pedras.</li>
</ol>
<p>No cubo, use lado × lado × lado ÷ 1.000. No cilindro em pé, use 3,1416 × raio × raio × altura ÷ 1.000, e lembre que o raio é metade do diâmetro.</p>

<h2 id="exemplo">Exemplo: aquário de 100 × 40 × 50 cm</h2>
<div class="table-wrap"><table class="ptbl">
<tr><th>Etapa</th><th>Conta</th><th>Resultado</th></tr>
<tr><td>Volume total</td><td>100 × 40 × 50 ÷ 1.000</td><td>200 litros</td></tr>
<tr><td>Água até 46 cm</td><td>100 × 40 × 46 ÷ 1.000</td><td>184 litros</td></tr>
<tr><td>Menos 10% de substrato e decoração</td><td>184 × 0,90</td><td>165,6 litros</td></tr>
</table></div>
<p>Ou seja, o aquário vendido como “200 litros” tem cerca de <strong>166 litros de água</strong>. É esse número que vale para remédio, condicionador e quantidade de peixes.</p>

<h2 id="tabela">Tabela: medidas e litros de aquários comuns</h2>
<p>As medidas estão na ordem comprimento × largura × altura. Os litros úteis consideram a água 4 cm abaixo da borda e 10% de substrato e decoração.</p>
<div class="table-wrap"><table class="ptbl">
<tr><th>Medidas</th><th>Volume total</th><th>Litros úteis</th></tr>""" + _rows() + """</table></div>

<h2 id="uteis">Por que os litros úteis importam</h2>
<ul>
<li><strong>Remédios:</strong> a dose é por litro de água. Calcular pelo volume total pode causar superdosagem. Veja um caso prático no <a href="/pt-br/guides/ich-treatment/">tratamento do íctio</a>.</li>
<li><strong>Ciclagem:</strong> a dose de amônia também depende do volume real. Confira o passo a passo da <a href="/pt-br/guides/how-to-cycle-a-fish-tank/">ciclagem do aquário</a>.</li>
<li><strong>TPA:</strong> saber quantos litros são 30% evita trocar água demais ou de menos.</li>
<li><strong>Peso:</strong> cada litro de água doce pesa cerca de 1 kg. Some o vidro, o substrato, as pedras e o móvel. Para aquários grandes em apartamento, consulte um engenheiro.</li>
</ul>

<h2 id="peixes">Quantos peixes por litro?</h2>
<p>A regra de “1 cm de peixe por litro” serve só como primeira noção, e apenas para peixes pequenos. Ela ignora o formato do corpo, a sujeira que cada espécie produz, o comportamento e o espaço para nadar. Um oscar de 25 cm não vive bem em 25 litros. Use os litros úteis, pense no tamanho adulto e respeite o mínimo de cada espécie e do cardume. Para montar um aquário com betta, por exemplo, veja os <a href="/pt-br/guides/betta-fish-care/tank-mates/">peixes compatíveis com betta</a> separados por litros.</p>
""",
 "faq": [
  ("Como calcular litros de aquário?", "Multiplique comprimento, largura e altura em centímetros e divida por 1.000. Use as medidas internas e, para saber a água real, a altura até onde você enche. Depois desconte cerca de 10% de substrato e decoração."),
  ("Quantos litros tem um aquário de 1 m por 40 por 50?", "100 × 40 × 50 ÷ 1.000 = 200 litros no total. Com a água 4 cm abaixo da borda e 10% de substrato e decoração, ficam cerca de 166 litros úteis."),
  ("Quantos litros tem um aquário de 70x40x40?", "70 × 40 × 40 ÷ 1.000 = 112 litros no total. Os litros úteis ficam perto de 91."),
  ("Quantos litros tem um aquário de 100x50x50?", "100 × 50 × 50 ÷ 1.000 = 250 litros no total. Os litros úteis ficam perto de 207."),
  ("Por que o resultado é menor do que o anunciado na loja?", "A loja costuma usar as medidas externas e o aquário cheio até a borda. Na prática, o vidro, a margem até a borda, o substrato e a decoração reduzem o volume de água."),
  ("Quanto pesa um aquário de 200 litros cheio?", "Só a água pesa perto de 200 kg. Com vidro, substrato, pedras e móvel, o conjunto passa disso com folga, então confira se o móvel e o piso aguentam."),
 ],
 "method": "O cálculo usa a relação exata de 1 litro para 1.000 cm³. A margem de 4 cm até a borda e os descontos de 10 a 20% para substrato e decoração são estimativas práticas. O peso considera cerca de 1 kg por litro de água doce e não inclui vidro, móvel ou decoração.",
 "refs": [],
 "script": """(function(){var $=function(i){return document.getElementById(i)},n=function(i){return parseFloat(String($(i).value).replace(',','.'))};
var f=function(x,d){return x.toLocaleString('pt-BR',{maximumFractionDigits:d==null?(x<100?1:0):d})};
function shape(){var s=$('v-f').value;$('l-c').textContent=s==='r'?'Comprimento interno (cm)':s==='c'?'Lado interno (cm)':'Diâmetro interno (cm)';$('b-l').hidden=s!=='r';$('b-a').hidden=s==='c';}
$('v-f').addEventListener('change',shape);shape();
$('v-go').addEventListener('click',function(){var s=$('v-f').value,c=n('v-c'),l=s==='r'?n('v-l'):c,a=s==='c'?c:n('v-a'),w=$('v-n').value===''?a:n('v-n'),o=$('v-out');o.hidden=false;
if(!(c>0)||!(l>0)||!(a>0)||!(w>0)){o.innerHTML='<p class="calc-err">Preencha as medidas em centímetros.</p>';return;}
if(w>a){o.innerHTML='<p class="calc-err">A altura da água não pode ser maior do que a altura do aquário.</p>';return;}
var b=s==='v'?Math.PI*c*c/4:c*l,t=b*a/1000,h=b*w/1000,u=h*(1-(+$('v-d').value)/100);
o.innerHTML='<div class="calc-big">'+f(u)+' litros úteis</div><ul><li>Volume total do aquário: <strong>'+f(t)+' litros</strong></li><li>Até a altura da água: <strong>'+f(h)+' litros</strong></li><li>Peso só da água: <strong>cerca de '+f(u)+' kg</strong></li><li>TPA de 30%: <strong>'+f(u*.3)+' litros</strong></li></ul><p class="calc-note">Use os litros úteis para remédios, condicionador e lotação.</p>';
if(typeof window.gtag==='function')window.gtag('event','tool_calculate',{tool:'aquarium-volume',locale:'pt-BR'});});})();""",
}
