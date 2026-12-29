#!/usr/bin/env python3
"""Portuguese reader-facing copy for xindun-power news page 5.

Listing: https://www.xindun-power.com/news/5.html
The WordPress title is already the page H1; do not prepend an 18pt title in the body.
Featured images stay out of the body. Extra images use {img1}, {img2}, ...
"""

from __future__ import annotations

import re

ARTICLES = [
    {
        "source_url": "https://www.xindun-power.com/industry-news/how-to-choose-the-right-photovoltaic-power-converter-for-your-application.html",
        "title_en": "How to Choose the Right Photovoltaic Power Converter for Your Application?",
        "title_pt": "Como escolher o conversor de energia fotovoltaica certo para a sua aplicação?",
        "seo_title_pt": "Como escolher o conversor de energia fotovoltaica certo para a sua aplicação?",
        "focuskw_pt": "conversor de energia fotovoltaica",
        "description_pt": (
            "O conversor de energia fotovoltaica converte CC em CA estável e é um componente importante do sistema fotovoltaico. "
            "É adequado a aplicações residenciais, comerciais e industriais."
        ),
        "body_html": """
<p>Na última década, o mercado mundial de geração fotovoltaica manteve um crescimento rápido, e a energia solar passou gradualmente de fonte complementar a componente central da estrutura energética global. De acordo com o relatório «Trends in Photovoltaic Applications 2025» do Photovoltaic Power Systems Programme da Agência Internacional de Energia (IEA PVPS), no final de 2024 a capacidade fotovoltaica instalada acumulada no mundo tinha ultrapassado 2,26 TW (cerca de 2260 GW), o que representa um aumento de quase dez vezes face aos menos de 230 GW instalados em 2015. Então, porque é que cada vez mais famílias, empresas e grandes centrais se concentram na geração fotovoltaica? E que equipamento central do sistema fotovoltaico assegura a conversão eficiente da eletricidade e um fornecimento estável? A resposta é o componente central do sistema fotovoltaico: o conversor de energia fotovoltaica. A seguir, aprofundamos a importância do conversor de energia fotovoltaica no sistema fotovoltaico.</p>
<h2>O que é o conversor de energia fotovoltaica no sistema fotovoltaico?</h2>
<p>O conversor de energia fotovoltaica é um dispositivo-chave do sistema fotovoltaico, responsável pela conversão e pelo controlo da energia. A sua função principal é converter a corrente contínua (CC) gerada pelos painéis fotovoltaicos em corrente alternada (CA) para a carga. Durante a geração solar, a eletricidade produzida pelos painéis fotovoltaicos é CC, e a tensão e a corrente flutuam constantemente com a intensidade da luz solar, a temperatura e as condições ambientais. A maioria dos aparelhos elétricos precisa de corrente alternada (CA) estável. Por isso, o conversor de energia fotovoltaica desempenha um duplo papel: o de «conversor de energia» e o de «regulador do sistema».</p>
<p>O conversor de energia fotovoltaica trabalha normalmente em conjunto com um controlador solar MPPT e uma bateria. O controlador solar MPPT segue em tempo real o ponto ótimo de funcionamento dos painéis fotovoltaicos, garantindo uma saída eficiente dos painéis em condições de luz variáveis. Combinado com baterias, o conversor fotovoltaico atua como núcleo da gestão de energia, programando de forma inteligente a energia solar, a rede e a bateria. Durante o dia, o conversor fotovoltaico dá prioridade a alimentar a carga com energia fotovoltaica e usa o excedente para carregar a bateria. À noite, ou quando a luz solar é insuficiente, o sistema recorre automaticamente à energia da bateria para continuar a fornecer eletricidade, alcançando assim um fornecimento estável 24 horas por dia. Esta combinação de conversor de energia fotovoltaica e bateria resolve de forma eficaz o problema da intermitência da geração fotovoltaica e melhora a fiabilidade e a eficiência do sistema.</p>
<h2>Porque é que escolher o conversor de energia fotovoltaica certo importa?</h2>
<p>A escolha do conversor fotovoltaico afeta diretamente a eficiência de geração e o funcionamento do sistema. Se a potência nominal do conversor fotovoltaico não corresponder ao campo fotovoltaico ou à procura da carga, o sistema não consegue funcionar durante longos períodos no intervalo ótimo. Por exemplo, um conversor de energia fotovoltaica com capacidade insuficiente tende a limitar a potência com frequência em condições de elevada irradiância; já um conversor fotovoltaico com capacidade excessiva faz o equipamento trabalhar com cargas baixas durante longos períodos, reduzindo a eficiência de conversão e aumentando o investimento inicial. Por isso, ao comprar um conversor fotovoltaico, o tamanho deve ser escolhido com base na procura real de potência da carga e no cenário concreto de aplicação, para garantir um funcionamento estável do sistema.</p>
<h2>Em que cenários é adequado aplicar o conversor de energia fotovoltaica?</h2>
<p>Com a popularização da geração fotovoltaica, o conversor de energia fotovoltaica tem sido amplamente usado em casas, hospitais, zonas rurais remotas, projetos governamentais, indústria e comércio. Quer se trate de instalações públicas com elevadas exigências de estabilidade do fornecimento, quer de utilizadores comerciais e industriais que pretendem reduzir os custos de eletricidade e melhorar a eficiência energética, o conversor de energia fotovoltaica desempenha um papel central na conversão e no despacho de energia dentro do sistema. Os conversores de energia fotovoltaica da Xindun Power foram exportados para mais de 100 países. Temos uma grande quantidade de casos de aplicação bem-sucedidos, fornecendo energia estável e reduzindo os custos de eletricidade a mais de 100 000 utilizadores comerciais e residenciais, e trazendo também benefícios de retorno do investimento a longo prazo aos nossos clientes. A nossa equipa de I&amp;D também presta serviços de personalização OEM para necessidades especiais de projetos comerciais, o que tem merecido elevado reconhecimento e elogios dos clientes. A figura seguinte mostra o feedback dos nossos casos de aplicação bem-sucedidos:</p>
<p>{img1}</p>
<h2>Como escolher o conversor de energia fotovoltaica certo?</h2>
<p>Ao selecionar um conversor de energia fotovoltaica, é preciso considerar a procura real da carga e os diferentes cenários de consumo, para escolher a configuração de potência adequada, a compatibilidade com o armazenamento de energia e outros fatores. Escolher um conversor de energia fotovoltaica já comprovado no mercado, com muitos casos de aplicação e adequado a vários cenários, conduz muitas vezes a uma implementação mais eficiente do sistema e reduz os riscos posteriores de operação e manutenção. Com base nas diferentes necessidades de aplicação, a Xindun Power oferece 8 conversores de energia fotovoltaica fiáveis:</p>
<div style="overflow: auto;"><table border="1" cellspacing="0" style="width: 750px;">
<tbody>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img2}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Conversor de energia fotovoltaica da série HFP-C 4.3KW-12.3KW</p>
<p>CC 24/48 V para CA 220/230/240 V</p>
<p>Tem um aspeto elegante e um desenho com faixa de luz RGB em anel; suporta dupla saída CA, podendo alimentar em simultâneo a carga principal e a segunda carga.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img3}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Conversor de energia fotovoltaica da série HU 10KW-12KW</p>
<p>CC 48 V para CA 110 V/220 V, 120 V/240 V</p>
<p>O desenho multifuncional suporta saída e entrada em fase dividida, bem como saída e entrada monofásicas, sendo adequado a regiões das Américas com normas de dupla tensão. Podem funcionar até 6 unidades em paralelo para responder às necessidades de expansão do projeto.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img4}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Conversor de energia fotovoltaica da série HFP 1KW-12.3KW</p>
<p>CC 12/24/48 V para CA 220/230/240 V</p>
<p>Vários modos de funcionamento: comutação flexível entre os modos off-grid, on-grid e híbrido. Pode funcionar normalmente sem bateria.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img5}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Conversor de energia fotovoltaica trifásico da série HDSX 3.2KW-160KW</p>
<p>CC 48/96/192/384 V para CA 384/400 V</p>
<p>Suporta carga trifásica 100% desequilibrada, saída monofásica e saída trifásica, para responder às necessidades de geração de grandes empresas industriais e comerciais.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img6}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Conversor fotovoltaico de fase dividida da série LU 3KW-12KW</p>
<p>CC 48 V para CA N-L1: 80 VCA-133 VCA (105 VCA)/85 VCA-138 VCA (110 VCA) 90 VCA-143 VCA (115 VCA)/95 VCA-148 VCA (120 VCA)</p>
<p>L1-N-L2 105 VCA: (L1-L2: 160 VCA~266 VCA, L1-N/L2-N: 80 VCA~133 VCA) 110 VCA: (L1-L2: 170 VCA~276 VCA, L1-N/L2-N: 85 VCA~138 VCA) 115 VCA: (L1-L2: 180 VCA~286 VCA, L1-N/L2-N: 90 VCA~143 VCA) 120 VCA: (L1-L2: 190 VCA~296 VCA, L1-N/L2-N: 95 VCA~148 VCA)</p>
<p>Suporta saída e entrada em fase dividida, entrada em fase dividida e entrada monofásica; desenho de montagem na parede, fácil de instalar e que poupa espaço.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img7}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Conversor de energia fotovoltaica da série WF 700W-40KW</p>
<p>CC 12/24/48/96/240/384 V para CA 110/120/220/230/240 V</p>
<p>Concebido para funcionamento em baixa frequência, a corrente da rede é ajustável de 0-20 A e oferece dois modos de funcionamento ajustáveis: prioridade da rede e prioridade do conversor.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img8}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Conversor de energia fotovoltaica da série LF 1KW-12KW</p>
<p>CC 12/24/48 V para CA 110/120/220/230/240 V</p>
<p>Oferece corrente da rede ajustável de 0-30 A e acrescenta uma função de consulta de códigos de falha, permitindo ao utilizador acompanhar em tempo real o estado do conversor fotovoltaico.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img9}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Gerador fotovoltaico tudo-em-um da série ESS-Li 300W-7KW</p>
<p>CC 12,8/25,6/51,2 V para CA 110 VCA/120 VCA/220 VCA/230 VCA/240 VCA</p>
<p>Adota um desenho integrado: conversor fotovoltaico + controlador solar MPPT + bateria de lítio, com várias interfaces de saída plug and play, sem instalação complicada, podendo alimentar diretamente a carga.</p>
</td>
</tr>
</tbody>
</table></div>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/what-is-10kw-split-phase-inverter-and-how-does-it-work.html",
        "title_en": "What Is 10KW Split Phase Inverter and How Does It Work?",
        "title_pt": "O que é o inversor de fase dividida de 10 kW e como funciona?",
        "seo_title_pt": "O que é o inversor de fase dividida de 10 kW e como funciona?",
        "focuskw_pt": "inversor de fase dividida 10kw",
        "description_pt": (
            "Este artigo apresenta o princípio de funcionamento do inversor de fase dividida de 10 kW e as suas vantagens "
            "de aplicação em países com dupla tensão, ajudando os clientes a compreendê-lo rapidamente."
        ),
        "body_html": """
<p>Em alguns países e regiões, a eletricidade residencial e comercial usa uma norma de alimentação com dupla tensão. Mercados como a Venezuela, o México e o Brasil precisam de 110 V/120 V para iluminação e aparelhos de baixa potência, e de 220 V/240 V para acionar cargas de elevada potência, como aparelhos de ar condicionado, bombas de água e fogões elétricos. Para cumprir os requisitos desta norma de dupla tensão, o inversor de fase dividida consegue fornecer de forma estável uma tensão de fase dividida de 120 V/240 V ou 110 V/220 V. Um único sistema pode cobrir cargas de diferentes níveis de tensão em toda a casa, pelo que é amplamente usado em sistemas solares residenciais, agrícolas e comerciais de pequena escala em países com dupla tensão, e tornou-se a solução dominante nesses mercados.</p>
<p>Em contraste, o inversor monofásico, com o seu modo de saída de uma só tensão, não consegue adaptar-se diretamente a ambientes de dupla tensão. Muitas vezes exige transformadores elevadores/redutores adicionais, ou até vários sistemas de inversores, aumentando o custo do equipamento e da instalação, a complexidade do sistema e reduzindo a estabilidade e a segurança de funcionamento a longo prazo. A Xindun Power apresenta em profundidade o inversor de fase dividida de 10 kW no artigo seguinte.</p>
<h2>O que é o inversor de fase dividida de 10 kW?</h2>
<p>O inversor de fase dividida de 10 kW tem uma potência nominal de saída de 10 quilowatts. Converte principalmente a corrente contínua (CC) gerada pelos painéis solares/bateria em corrente alternada (CA) utilizável pela carga. Ao contrário do inversor monofásico típico, não se limita a fornecer uma única tensão CA. Em vez disso, através do desenho do circuito interno, gera em simultâneo duas saídas CA de 120 V, desfasadas 180°, criando uma saída padrão de 240 V entre as duas fases. Por exemplo, num sistema típico de 120 V/240 V, o inversor de fase dividida fornece duas fases independentes de 120 V. Estas duas fases são ligadas à terra através de uma tomada central, criando uma diferença de tensão de 240 V. Esta estrutura de saída em fase dividida permite aos inversores satisfazer as necessidades de iluminação e de pequenos aparelhos que exigem tensões mais baixas (por exemplo, 120 V), bem como alimentar facilmente equipamentos maiores, como máquinas de lavar, secadores e aparelhos de ar condicionado que exigem tensões mais altas (por exemplo, 240 V).</p>
<h2>Porque escolher o inversor de fase dividida de 10 kW em vez do inversor monofásico?</h2>
<p>Nos países com saída de dupla tensão, o inversor monofásico só consegue fornecer uma tensão fixa. Quando o sistema inclui tanto cargas de baixa tensão como equipamentos de alta tensão, são necessários transformadores adicionais ou vários inversores para obter a correspondência de tensão. Já o inversor de fase dividida, ao dividir a saída de fase, consegue fornecer duas tensões em simultâneo a partir de um único inversor, dispensando transformadores elevadores ou redutores adicionais. Isto não só reduz as perdas de energia durante a conversão, como também diminui o risco de falha do sistema, resultando numa estrutura de alimentação global mais simples e fiável.</p>
<h2>Que cargas pode o inversor de fase dividida de 10 kW alimentar?</h2>
<p>O inversor de fase dividida de 10 kW tem uma gama de cargas ampla, cobrindo vários aparelhos elétricos em contextos residenciais e comerciais de pequena escala. Com base nos requisitos de tensão, pode dividir-se em duas categorias principais:</p>
<p>Cargas de baixa tensão 120 V/110 V: o inversor de fase dividida de 10 kW consegue responder facilmente às necessidades elétricas domésticas do dia a dia, como iluminação, televisão, frigoríficos, micro-ondas, computadores e outros pequenos aparelhos comuns. Estas cargas têm normalmente uma potência de alguns watts a várias centenas de watts, garantindo um fornecimento estável e contínuo para satisfazer as necessidades básicas da casa e do trabalho.</p>
<p>Cargas de alta tensão 240 V/220 V: estas cargas são sobretudo equipamentos de elevada potência, com requisitos mais altos de tensão e de potência, que o inversor monofásico tradicional dificilmente consegue satisfazer. Um inversor de fase dividida de 10 kW consegue alimentar facilmente estas cargas, tais como: ar condicionado central residencial (1-2 cavalos), termoacumuladores elétricos (4-6 kW), máquinas de lavar, secadores, máquinas de lavar loiça, etc. Tomando como exemplo um aparelho de ar condicionado central doméstico comum de 2 cavalos, a sua potência de funcionamento é de cerca de 2-3 kW, e a potência de funcionamento do termoacumulador elétrico é de cerca de 4-5 kW. Quando ambos funcionam em simultâneo, a potência total é de cerca de 6-8 kW, ainda dentro da potência nominal de 10 kW. O inversor consegue acioná-los de forma estável, pelo que não há motivo para preocupações com capacidade de carga insuficiente.</p>
<p>Seguem-se 3 inversores de fase dividida de 10 kW da Xindun Power recomendados:</p>
<h2>Inversor de fase dividida de 10 kW da série HU</h2>
<p>Tensão da bateria: CC 48 V</p>
<p>Entrada e saída: CA 100/105/110/120 V</p>
<p>L1-N-L2 (L1-L2: 200/210/220/240 VCA; L1-N/L2-N: 100/105/110/120 VCA)</p>
<p>Características:</p>
<p>1. Suporta entrada e saída em fase dividida, bem como entrada e saída monofásicas no padrão dos EUA, permitindo que um só equipamento se adapte a vários sistemas de tensão;</p>
<p>2. Suporta definições de carga e descarga por horário, reduzindo de forma eficaz os custos de eletricidade quando combinado com estratégias de tarifação de ponta e vazio;</p>
<p>3. Suporta até 6 unidades a funcionar em paralelo, expansível de forma flexível para um sistema monofásico ou trifásico, para responder ao crescimento futuro da potência;</p>
<p>4. Adota um desenho de inversor de alta frequência, com maior eficiência de conversão, menor perda em vazio e maior poupança de energia no funcionamento a longo prazo;</p>
<p>5. Suporta alimentação híbrida a partir de energia solar e da rede, alcançando um fornecimento estável e otimizando a estrutura de utilização da energia;</p>
<p>6. Controlador solar MPPT integrado, com entrada FV até 500 V, melhorando o aproveitamento da energia solar e simplificando a configuração dos componentes;</p>
<p>7. Suporta ativação de bateria de lítio e comunicação BMS, melhorando a compatibilidade da bateria e a segurança de funcionamento do sistema;</p>
<p>8. Uma única unidade pode alimentar diretamente a carga sem baterias, reduzindo o investimento inicial do sistema;</p>
<p>9. Suporta vários métodos de comunicação externa, para uma monitorização remota e uma gestão do sistema convenientes;</p>
<p>Este é o esquema de ligação do inversor de fase dividida da série HU:</p>
<p>Funcionamento em paralelo monofásico</p>
<p>{img1}</p>
<p>Funcionamento em paralelo de fase dividida</p>
<p>{img2}</p>
<p>Funcionamento em paralelo bifásico de fase dividida</p>
<p>{img3}</p>
<p>Funcionamento em paralelo trifásico</p>
<p>{img4}</p>
<h2>Inversor de fase dividida de 10 kW da série LU</h2>
<p>Tensão da bateria: CC 48 V</p>
<p>Entrada e saída:</p>
<p>N-L1: 80 VCA-133 VCA (105 VCA)/85 VCA-138 VCA (110 VCA)</p>
<p>90 VCA-143 VCA (115 VCA)/95 VCA-148 VCA (120 VCA)</p>
<p>L1-N-L2</p>
<p>105 VCA: (L1-L2: 160 VCA~266 VCA, L1-N/L2-N: 80 VCA~133 VCA)</p>
<p>110 VCA: (L1-L2: 170 VCA~276 VCA, L1-N/L2-N: 85 VCA~138 VCA)</p>
<p>115 VCA: (L1-L2: 180 VCA~286 VCA, L1-N/L2-N: 90 VCA~143 VCA)</p>
<p>120 VCA: (L1-L2: 190 VCA~296 VCA, L1-N/L2-N: 95 VCA~148 VCA)</p>
<p>N-L1: 105 VCA±2%/110 VCA±2%/115 VCA±2%/120 VCA±2%</p>
<p>N-L2: 105 VCA+2%/110 VCA+2%/115 VCA+2%/120 VCA±2%</p>
<p>L1-L2: 210 VCA±2%/220 VCA±2%/230 VCA±2%/240 VCA±2%</p>
<p>Características:</p>
<p>1. Suporta entrada e saída em fase dividida, ou entrada em fase dividida e entrada monofásica, adaptando-se de forma flexível a diferentes normas de tensão e ambientes de alimentação;</p>
<p>2. Desenho de baixa frequência, elevada eficiência do inversor, saída em onda senoidal pura, adequado a várias cargas;</p>
<p>3. Suporta comunicação BMS da bateria de lítio, melhorando a compatibilidade da bateria e a segurança de funcionamento;</p>
<p>4. Adota um desenho de aspeto totalmente novo, com controlador MPPT integrado opcional, resultando numa estrutura de sistema mais compacta;</p>
<p>5. Suporta várias definições de modo de funcionamento para responder a diferentes necessidades de aplicação, como off-grid e standby;</p>
<p>6. Corrente de carga da rede ajustável, permitindo uma configuração flexível do sistema de acordo com diferentes capacidades de bateria;</p>
<p>7. Desenho de montagem na parede, instalação fácil, poupança de espaço;</p>
<p>8. Pode ser ligado a geradores a gasóleo ou a gasolina para funcionamento contínuo em redes instáveis ou ambientes adversos;</p>
<p>Este é o esquema de ligação do inversor de fase dividida da série LU:</p>
<p>Funcionamento do sistema monofásico</p>
<p>{img5}</p>
<p>Funcionamento do sistema de fase dividida</p>
<p>{img6}</p>
<h2>Inversor de fase dividida de 10 kW da série WF</h2>
<p>Tensão da bateria: CC 48/96/192 V</p>
<p>Entrada e saída: CA 110/120/220/230/240 V</p>
<p>Características:</p>
<p>1. Corrente de carga CA ajustável de 0–20 A, permitindo maior flexibilidade na capacidade da bateria e na configuração do sistema;</p>
<p>2. Oferece os modos de funcionamento de prioridade CA e de prioridade do inversor, para se adaptar a diferentes cenários de aplicação;</p>
<p>3. Suporta visualização de códigos de falha, proporcionando uma visão clara do estado do equipamento e facilitando uma manutenção mais eficiente;</p>
<p>4. Compatível com entrada de gerador a gasóleo/gasolina, garantindo funcionamento contínuo em ambientes de alimentação adversos;</p>
<p>5. Controlador solar MPPT opcional para melhorar o aproveitamento da energia solar;</p>
<p>6. O desenho de baixa frequência garante um funcionamento estável e fornece energia em onda senoidal pura de elevada qualidade;</p>
<p>7. Equipado com interface de comunicação RS485, com aplicação móvel opcional para monitorização e gestão remotas.</p>
<p>Este é o esquema de ligação do inversor de fase dividida da série WF:</p>
<p>Funcionamento do sistema monofásico</p>
<p>{img7}</p>
<p>Funcionamento do sistema de fase dividida</p>
<p>{img8}</p>
<p>Os três modelos de inversores de fase dividida acima referidos são os tipos de inversor mais populares no mercado das Américas. Como fabricante de inversores, a Xindun Power oferece inversores monofásicos, de fase dividida e trifásicos, com potências de 300 W a 160 kW, respondendo de forma flexível às normas de tensão e aos requisitos de projeto de diferentes países e regiões em todo o mundo. Quer se trate de utilizadores residenciais, empresas ou projetos de engenharia, a Xindun Power está empenhada em fornecer aos clientes soluções de conversão de energia estáveis, fiáveis e altamente adaptáveis.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/will-3000-watt-pure-sine-wave-inverter-run-a-house.html",
        "title_en": "Will 3000 Watt Pure Sine Wave Inverter Run a House?",
        "title_pt": "Um inversor de onda senoidal pura de 3000 W consegue alimentar uma casa?",
        "seo_title_pt": "Um inversor de onda senoidal pura de 3000 W consegue alimentar uma casa?",
        "focuskw_pt": "inversor de onda senoidal pura 3000 watt",
        "description_pt": (
            "Um inversor de onda senoidal de 3000 W consegue alimentar uma casa? Este artigo analisa a carga real, "
            "o sistema de baterias e as características da saída em onda senoidal pura, para ajudar os clientes a determinar "
            "se consegue satisfazer as necessidades diárias e de emergência da habitação."
        ),
        "body_html": """
<p>Quando um corte súbito de energia paralisa o fornecimento elétrico de uma casa, a maioria das famílias opta por instalar um sistema de energia solar. De acordo com o nosso inquérito, a pergunta mais frequente que os utilizadores fazem ao comprar inversores aos nossos distribuidores é: «Um inversor de onda senoidal pura de 3000 W consegue realmente suportar as necessidades diárias de eletricidade de uma casa?» A seguir, analisamos esta questão com base em cenários reais de consumo doméstico, nos requisitos de potência dos aparelhos e no desempenho central do inversor de onda senoidal pura de 3000 W.</p>
<p>Antes de comprar, precisamos de conhecer o consumo real da carga da nossa casa, para melhor escolher a potência adequada do inversor e evitar situações como «potência insuficiente para acionar os aparelhos essenciais» ou «potência excessiva a causar desperdício de energia».</p>
<p>A função central do inversor de onda senoidal pura de 3000 W é converter de forma eficiente a corrente contínua (CC) fornecida pelos painéis solares ou pela bateria em corrente alternada (CA) de onda senoidal pura, consistente com a da rede. Esta forma de onda suave evita impactos em aparelhos como aparelhos de ar condicionado e frigoríficos, e alimenta facilmente equipamentos de precisão como computadores e routers. Em contraste, a onda senoidal modificada, com uso prolongado, pode fazer os aparelhos sobreaquecer, aumentar o ruído ou até danificá-los, não sendo adequada ao funcionamento estável a longo prazo de um sistema solar doméstico. Muitos utilizadores interpretam erradamente 3000 watts como «potência máxima instantânea», mas na realidade trata-se da potência nominal que pode ser fornecida de forma contínua em condições estáveis de energia solar. O funcionamento estável é possível desde que a potência total da carga doméstica não ultrapasse 3000 watts. Alguns aparelhos domésticos, como frigoríficos e aparelhos de ar condicionado, geram correntes de arranque superiores à potência nominal. O inversor de onda senoidal pura de 3000 W da Xindun tem uma capacidade de carga de pico instantânea de quase três vezes, lidando facilmente com o pico de corrente no arranque dos aparelhos e garantindo um fornecimento doméstico estável e contínuo.</p>
<h2>Então, o que pode fazer um inversor de onda senoidal pura de 3000 W?</h2>
<p>3000 watts é uma potência de gama média, suficiente para as necessidades diárias de eletricidade de uma casa típica. Por exemplo, numa habitação típica, a iluminação quotidiana (10 lâmpadas LED) ronda os 150 watts, um frigorífico cerca de 200 watts, uma televisão LCD cerca de 100 watts, um computador de secretária cerca de 250 watts, uma panela de arroz cerca de 700 watts e uma máquina de lavar cerca de 300 watts. Mesmo que todos estes aparelhos de uso comum funcionem em simultâneo, o consumo total é apenas 150 + 200 + 100 + 250 + 700 + 300 = 1700 watts, muito abaixo do limite de potência nominal de 3000 watts.</p>
<p>O inversor de onda senoidal pura de 3000 W também consegue fazer funcionar facilmente aparelhos de elevada potência, como aparelhos de ar condicionado e termoacumuladores. Tomando como exemplo um aparelho de ar condicionado de 1,5 cavalos, a potência nominal de arrefecimento é de cerca de 1100 watts, a potência de aquecimento de cerca de 2200 watts e a potência de pico no arranque de cerca de 3300 watts. O inversor de onda senoidal pura de 3000 W da Xindun tem uma capacidade superior de carga de pico instantânea, lidando facilmente com esta corrente de arranque e garantindo o arranque e o funcionamento suaves do aparelho de ar condicionado. Mesmo quando o aparelho de ar condicionado de 1,5 cavalos, o frigorífico, a televisão e a iluminação estão todos ligados em simultâneo, o consumo total é apenas de cerca de 2200 + 200 + 100 + 150 = 2650 watts, ainda dentro do intervalo de funcionamento estável do inversor.</p>
<h2>Durante quanto tempo pode um inversor de onda senoidal pura de 3000 W funcionar numa casa?</h2>
<p>A resposta depende da capacidade da bateria, da tensão do sistema e da carga real. Normalmente, o inversor de onda senoidal pura de 3000 W para um sistema solar doméstico é combinado com uma bateria de 24 V/48 V. Quanto maior a capacidade da bateria e mais alta a tensão do sistema, mais tempo dura o fornecimento nas mesmas condições de carga. Por exemplo, um sistema comum de bateria de 24 V com uma bateria de 24 V 200 Ah tem uma capacidade de armazenamento de cerca de 4,8 kWh. Com uma carga de cerca de 1000 W, pode fornecer energia contínua durante cerca de 4–5 horas; se a carga aumentar para 2000 W, o tempo de funcionamento desce para cerca de 2 horas. Usar um sistema de bateria de 48 V, com a mesma capacidade de bateria, resulta numa corrente de sistema mais baixa, menores perdas na linha, maior eficiência global de funcionamento e um tempo útil mais estável, sendo adequado a casas com fornecimento de longo prazo ou grandes flutuações de carga. Recomendamos usar o inversor e a bateria em conjunto. Isto permite prolongar o tempo de utilização da eletricidade, usando energia solar durante o dia e energia da bateria à noite, garantindo que os aparelhos da casa funcionam normalmente mesmo em ambiente off-grid.</p>
<p>O inversor de onda senoidal pura de 3000 W consegue satisfazer as necessidades básicas de energia da maioria das casas durante cortes de energia ou em cenários off-grid. A Xindun Power é um fabricante profissional de inversores há 21 anos, fornecendo apoio energético estável a mais de 200 000 famílias em todo o mundo. Todos os nossos produtos inversores suportam saída em onda senoidal pura, com potência de saída consistente com a da rede, acionando em segurança vários aparelhos domésticos e equipamentos eletrónicos de precisão, e garantindo energia doméstica estável e fiável mesmo em off-grid ou em situações de emergência. Também oferecemos uma gama de potência ultralarga, de 300 watts a 160 quilowatts, e fornecemos componentes de sistema compatíveis, como baterias, controladores solares e painéis solares. Se não tiver a certeza de como montar corretamente um sistema solar, podemos prestar apoio técnico individualizado e desenho de soluções à medida, para ajudar os clientes a construir de forma eficiente e fiável um sistema solar completo para a casa.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/why-solar-battery-backup-inverter-is-essential-for-power-backup.html",
        "title_en": "Why Solar Battery Backup Inverter Is Essential for Power Backup？",
        "title_pt": "Porque é que o inversor solar de backup com bateria é essencial para o backup de energia?",
        "seo_title_pt": "Porque é que o inversor solar de backup com bateria é essencial para o backup de energia?",
        "focuskw_pt": "inversor solar de backup com bateria",
        "description_pt": (
            "O inversor solar de backup com bateria é um sistema solar de reserva composto por inversor solar e bateria de armazenamento. "
            "É adequado a ambientes off-grid ou com energia instável, fornecendo um apoio energético contínuo e estável à carga."
        ),
        "body_html": """
<p>Nos últimos anos, numerosos cortes de energia de grande escala a nível mundial evidenciaram o problema crescente da escassez de eletricidade. Os problemas comuns incluem cortes breves mas frequentes, quedas momentâneas de energia e flutuações de tensão. As flutuações de energia afetam gravemente o trabalho e a vida das pessoas. Por exemplo, em fases críticas de videoconferências remotas, um corte súbito pode interromper a rede, tornando irrecuperáveis os dados não guardados; cortes breves durante a noite podem deixar inoperacionais as câmaras de segurança e as fechaduras inteligentes. Para as empresas, mesmo um corte de apenas alguns minutos pode provocar o reinício dos sistemas de pagamento e atrasos na recuperação da rede, afetando diretamente o funcionamento normal.</p>
<p>Os utilizadores começam a perceber que depender apenas da rede elétrica não chega para cumprir os requisitos de um fornecimento contínuo. A adoção generalizada da energia solar está a mudar a forma como as pessoas obtêm eletricidade. À medida que o fornecimento contínuo se torna condição fundamental para a eficiência no trabalho, a segurança pessoal e até a estabilidade empresarial, os utilizadores estão a reavaliar o «backup de energia». Cada vez mais empresas e famílias optam por instalar um sistema solar de reserva para autoconsumo. O inversor solar de backup com bateria está a tornar-se gradualmente o núcleo da construção de um sistema solar de reserva fiável.</p>
<h2>O que é o inversor solar de backup com bateria?</h2>
<p>O inversor solar de backup com bateria é um sistema solar de reserva que combina o inversor solar com a bateria de armazenamento. Neste sistema, o inversor solar converte a corrente contínua (CC) gerada pelos painéis solares/bateria de armazenamento em corrente alternada (CA) utilizável por cargas residenciais ou comerciais, gerindo também de forma inteligente a distribuição de energia. A bateria de armazenamento guarda o excedente de energia. Quando há luz solar suficiente e a geração ultrapassa o consumo, o excedente é automaticamente armazenado na bateria, evitando o desperdício de energia renovável. Em casos de luz solar insuficiente (como em dias nublados ou à noite) ou de cortes súbitos, a energia CC armazenada é rapidamente convertida de novo em CA para continuar a alimentar as cargas críticas. A trabalhar em conjunto, o sistema melhora o aproveitamento da energia solar no funcionamento diário e serve de fonte de backup em emergências.</p>
<h2>Porque é tão importante o inversor solar de backup com bateria?</h2>
<p>Sem bateria, o inversor solar depende apenas da geração solar diurna e da rede, sem conseguir armazenar energia, o que resulta no desperdício do excedente diurno e numa taxa de aproveitamento da energia solar geralmente inferior a 50%. O inversor solar de backup com bateria, através de um controlo inteligente de carga e descarga, armazena o excedente diurno para uso nas horas de menor procura, quebrando por completo as limitações temporais do aproveitamento da energia solar e elevando o aproveitamento da energia renovável para mais de 80%, transformando a energia solar de «fonte complementar» em «fonte principal fiável». Em ambientes off-grid, os cortes da rede são muitas vezes súbitos e destrutivos, podendo durar de algumas horas a dezenas de horas e causando perdas incalculáveis a casas e empresas. O inversor solar de backup com bateria da Xindun Power tem capacidade de comutação ao nível dos milissegundos, atenuando de forma eficaz o impacto dos cortes de energia. As cargas podem receber imediatamente energia da bateria após um corte da rede, evitando uma série de problemas causados pela interrupção e garantindo a continuidade e a estabilidade do fornecimento.</p>
<h2>Quais são os benefícios de escolher o inversor solar de backup com bateria?</h2>
<p>O inversor solar de backup com bateria é habitualmente usado em ambientes off-grid ou de rede fraca, como zonas montanhosas remotas, zonas rurais e regiões com grandes flutuações de energia. Como fonte de energia preferencial, o inversor solar de backup com bateria não só otimiza o consumo de eletricidade através do armazenamento para corte de picos e da conversão eficiente, reduzindo as faturas de eletricidade e os custos de manutenção de casas e empresas, como também evita o elevado consumo e os custos de métodos tradicionais como os geradores a gasóleo em ambientes off-grid, reduzindo a dependência excessiva da rede elétrica e alcançando a autossuficiência energética.</p>
<h2>Porque escolher o inversor solar de backup com bateria da Xindun Power?</h2>
<p>A Xindun Power é há mais de 20 anos um fabricante profissional de inversores solares, baterias, controladores solares e outros componentes de sistemas solares de reserva. O nosso inversor solar é compatível com vários tipos de bateria, como bateria de lítio e bateria de chumbo-ácido, permitindo aos clientes escolher de forma flexível a configuração da bateria com base nas necessidades reais de energia, nos cenários de aplicação e no orçamento. Em ambientes off-grid ou com energia instável, os inversores não só precisam de satisfazer as cargas diárias, como também de enfrentar desafios como choques de arranque, flutuações de tensão e funcionamento a longo prazo. Através da colaboração entre o inversor e a bateria de armazenamento, o sistema consegue responder prontamente às variações da carga e equilibrar a potência de saída, garantindo assim de forma mais eficaz um fornecimento ininterrupto. Em simultâneo, uma capacidade estável de controlo do inversor, combinada com uma gestão razoável da carga e descarga da bateria, ajuda a reduzir as perdas causadas por arranques frequentes e descargas anómalas, prolongando a vida útil da bateria e de todo o sistema.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/what-is-12-volt-to-220-volt-inverter.html",
        "title_en": "What is 12 Volt to 220 Volt Inverter?",
        "title_pt": "O que é o inversor de 12 volts para 220 volts?",
        "seo_title_pt": "O que é o inversor de 12 volts para 220 volts?",
        "focuskw_pt": "inversor 12 volt 220 volt",
        "description_pt": (
            "O inversor de 12 volts para 220 volts é um dispositivo que converte a energia CC de 12 volts dos painéis solares "
            "ou da bateria em energia CA de 220 volts, sendo habitualmente usado em cargas de potência baixa a média."
        ),
        "body_html": """
<p>Quando a energia é escassa, há cortes, a eletricidade é cara e a rede elétrica não cobre zonas remotas, a maioria das regiões recorre a um sistema de energia solar para gerar eletricidade e satisfazer as necessidades diárias. O inversor, como equipamento central do sistema solar, converte a corrente contínua (CC) fornecida pela bateria ou pelo painel solar na corrente alternada (CA) exigida pelos aparelhos elétricos. Isto permite que vários dispositivos alimentados a CA se libertem das limitações da rede fixa e alcancem um uso flexível da energia. Existem muitos tipos de inversores no mercado, com especificações diferentes consoante a tensão CC de entrada (como 12 volts, 24 volts, 48 volts) e a tensão CA de saída (como 110 volts, 220 volts, 240 volts). A CA de 220 volts é uma norma comum de rede, amplamente usada em muitos países e regiões do mundo, incluindo Tailândia, Índia, Filipinas, China, Reino Unido, Alemanha, Itália, Espanha, Países Baixos e Austrália. Hoje vamos concentrar-nos num tipo comum de inversor: o inversor de 12 volts para 220 volts.</p>
<h2>O que é o inversor de 12 volts para 220 volts?</h2>
<p>O inversor de 12 volts para 220 volts é um dispositivo de conversão de energia que converte a energia CC de entrada de 12 volts em energia CA de saída de 220 volts. A energia CC é depois convertida em CA através do inversor e, por fim, filtrada e regulada para fornecer uma CA padrão de 220 volts, garantindo que o equipamento elétrico ligado possa funcionar normalmente. O inversor de 12 volts para 220 volts é normalmente composto por interface de entrada, interface de saída, módulo central de conversão e módulo de proteção. A interface de entrada liga-se a uma fonte CC de 12 volts, como bateria de automóvel, packs portáteis de bateria de lítio e painéis solares; a interface de saída é uma tomada padrão, conveniente para ligar vários aparelhos elétricos de 220 volts; o módulo central de conversão é crucial para a conversão de energia, determinando a eficiência de conversão e a estabilidade da saída do inversor; o módulo de proteção oferece proteção contra sobrecorrente, sobretensão, subtensão e curto-circuito, garantindo de forma eficaz a segurança do inversor e dos dispositivos ligados.</p>
<h2>Que cargas são adequadas ao inversor de 12 volts para 220 volts?</h2>
<p>O inversor de 12 volts para 220 volts é amplamente usado em dispositivos do dia a dia e pode ser categorizado de acordo com a potência. Os inversores pequenos de 12 volts para 220 volts, com potência de 100 W-300 W, são adequados a dispositivos de baixa potência, como carregadores de telemóvel, carregadores de tablet, computadores portáteis, pequenos projetores, ventoinhas de mesa e lâmpadas LED. Os inversores de potência média, com 300 W-1000 W, são adequados a chaleiras elétricas, micro-ondas, panelas de arroz, máquinas de lavar e televisões. Os inversores de 12 volts para 220 volts de elevada potência, acima de 1000 W, podem satisfazer as necessidades de dispositivos de elevada potência, como aparelhos de ar condicionado e frigoríficos.</p>
<p>Ao usar o inversor para alimentar aparelhos elétricos, garanta que a potência nominal do inversor é superior à potência nominal do aparelho. Por exemplo, o consumo instantâneo de frigoríficos e aparelhos de ar condicionado no arranque é muito superior à potência nominal. Em geral, é necessário escolher um inversor com potência nominal 1,5-2 vezes o consumo instantâneo do aparelho, para evitar sobrecarga do inversor ou falha no arranque do aparelho por potência insuficiente.</p>
<h2>Porque escolher o inversor de 12 volts para 220 volts?</h2>
<p>A energia CC de 12 volts é comum no dia a dia, como na bateria do automóvel e nos packs portáteis de bateria de lítio, sendo fácil de obter. A CA de 220 volts é a norma de rede em muitos países e regiões do mundo, compatível com uma grande variedade de aparelhos elétricos, desde pequenos eletrodomésticos até algum equipamento industrial. Isto permite que os inversores de 12 volts para 220 volts sejam usados de forma flexível em vários cenários. Em comparação com inversores de outras especificações de tensão, os inversores de 12 volts para 220 volts são normalmente mais pequenos e leves, com modelos de potência baixa a média fáceis de transportar, ideais para campismo, viagens de carro e trabalho de campo. O utilizador só precisa de levar um inversor e uma bateria de 12 volts para alimentar vários aparelhos elétricos de 220 volts, melhorando muito a comodidade do uso de energia no exterior. Ao mesmo tempo, o custo é mais baixo, sendo adequado a utilizadores com orçamento limitado.</p>
<p>Como fabricante de inversores, a Xindun Power oferece inversores que cobrem as normas mundiais de tensão, de CC 12 volts a 384 volts e de CA 110 volts a 240 volts, com potência de 300 W a 160 kW. Estes inversores respondem às necessidades de vários sistemas de energia. Ao selecionar a tensão de entrada, a tensão de saída e a potência adequadas, os utilizadores podem encontrar o equilíbrio ótimo entre custo, eficiência e correspondência da carga, garantindo que o sistema permanece altamente eficiente, seguro e fiável no funcionamento real. Seguem-se alguns inversores Xindun recomendados que suportam saída de 12 volts para 220 volts:</p>
<div style="overflow: auto;"><table border="1" cellspacing="0" style="width: 750px;">
<tbody>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img1}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido da série HFP 1000W, 1300W, 1800W</p>
<p>Apresenta três modos de funcionamento flexíveis: off-grid, on-grid e híbrido. Também pode funcionar sem bateria.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img2}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor de baixa frequência da série LF 1000W, 1500W, 2000W</p>
<p>Adota um desenho de frequência de rede, um transformador toroidal de baixas perdas e uma corrente de carga da rede de 0-30 A, que pode ser ajustada de forma flexível; o desenho de montagem na parede poupa espaço e é adequado a uso industrial e civil.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img3}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor solar da série DF 1000W, 1500W, 2000W</p>
<p>Suporta ecrãs LCD internos e externos duplos; o ecrã externo opcional pode ser operado de forma fácil e rápida com um único interruptor de alimentação. Adequado a autocaravanas, carrinhas de restauração, barcos e outros veículos móveis.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img4}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor solar de fase dividida da série LS 1000W, 1500W, 2000W</p>
<p>Suporta saídas monofásicas e de fase dividida para responder a diferentes normas de tensão.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img5}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor solar da série WF 700W 1000W</p>
<p>O intervalo ajustável da corrente de carga CA é de 0-20 A, permitindo ao utilizador configurar de forma flexível a capacidade da bateria conforme a necessidade.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img6}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor solar da série WD 500W, 700W, 1000W</p>
<p>Concebido para frequência de rede, adota um transformador tipo UI de baixas perdas, alcançando uma eficiência de conversão do inversor até 95%.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img7}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Gerador solar tudo-em-um da série ESS-Li 300W 600W</p>
<p>Adota um desenho integrado, que reúne o inversor solar, o controlador solar MPPT e a bateria de lítio numa só unidade, com estrutura simples e sem necessidade de instalação complicada.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img8}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Gerador solar tudo-em-um da série ESS 500W</p>
<p>Integra controlador solar incorporado, controlador PWM e bateria de chumbo-ácido, para uma instalação fácil. Também dispõe de várias interfaces de saída plug and play, para uma utilização conveniente.</p>
</td>
</tr>
</tbody>
</table></div>
""".strip(),
    },
]


def assert_no_translate_error(text: str) -> None:
    if re.search(r"Error\s*500|Server Error", text, re.I):
        raise RuntimeError("Google Translate Error 500/Server Error found in Portuguese content")


def assert_article(art: dict) -> None:
    for key in ("title_pt", "seo_title_pt", "description_pt", "focuskw_pt", "body_html"):
        assert_no_translate_error(art[key])
    if "<a " in art["body_html"].lower() or "</a>" in art["body_html"].lower():
        raise RuntimeError(f"hyperlink in body: {art['title_en']}")
    if re.search(r"\{img0\}", art["body_html"]):
        raise RuntimeError(f"featured image must not be placed in the body: {art['title_en']}")
    if re.search(r"font-size:\s*18pt", art["body_html"], re.I):
        raise RuntimeError(f"Portuguese body must not prepend an 18pt title: {art['title_en']}")
