#!/usr/bin/env python3
"""Portuguese reader-facing copy for xindun-power news page 7.

Listing: https://www.xindun-power.com/news/7.html
The WordPress title is already the page H1; do not prepend an 18pt title in the body.
Featured images stay out of the body. Extra images use {img1}, {img2}, ...
"""

from __future__ import annotations

import re

ARTICLES = [
    {
        "source_url": "https://www.xindun-power.com/faq/what-is-pure-sine-wave-off-grid-solar-inverter.html",
        "title_en": "What Is Pure Sine Wave Off Grid Solar Inverter?",
        "title_pt": "O que é o inversor solar off-grid de onda senoidal pura?",
        "seo_title_pt": "O que é o inversor solar off-grid de onda senoidal pura?",
        "focuskw_pt": "inversor off-grid de onda senoidal pura",
        "description_pt": (
            "O inversor solar off-grid de onda senoidal pura converte a corrente contínua (CC) dos painéis solares "
            "ou das baterias em corrente alternada (CA) com a mesma qualidade da rede. Pode funcionar de forma "
            "independente e fornecer energia estável a várias cargas."
        ),
        "body_html": """
<p>Com a descida do custo dos painéis solares e a crescente adoção da energia solar, cada vez mais utilizadores instalam sistemas solares off-grid para satisfazer as suas necessidades de fornecimento de eletricidade. Os sistemas solares off-grid tornaram-se uma fonte de energia independente para zonas remotas, regiões com redes instáveis, energia de reserva residencial e projetos industriais e comerciais. Como núcleo da conversão de energia, o desempenho do inversor solar off-grid de onda senoidal pura determina diretamente a qualidade e a fiabilidade da energia do sistema, tornando-o um componente indispensável do sistema solar off-grid.</p>
<h2>O que é o inversor solar off-grid de onda senoidal pura?</h2>
<p>O inversor solar off-grid de onda senoidal pura é um equipamento de precisão que converte a corrente contínua (CC) gerada pelos painéis solares ou a CC armazenada nas baterias em corrente alternada (CA) com a mesma qualidade da rede elétrica. Fornece tensão e frequência de saída estáveis, alimentando de forma fiável os aparelhos elétricos. O inversor solar off-grid funciona independentemente da rede e é normalmente usado em conjunto com a bateria e o controlador solar. Quando há sol abundante, o inversor converte a eletricidade gerada pelos painéis solares em CA estável e armazena o excedente na bateria. Quando a luz solar é insuficiente ou à noite, o inversor passa automaticamente a retirar energia da bateria para continuar a alimentar as cargas, alcançando um modo de fornecimento independente em qualquer condição meteorológica.</p>
<p>A onda senoidal pura refere-se à «forma de onda de saída» do inversor. A onda senoidal pura é a forma de onda mais suave, a mais próxima da rede, com baixas harmónicas, baixo ruído e forte compatibilidade. Os inversores de onda senoidal pura de elevada qualidade têm normalmente uma distorção harmónica total (THD) inferior a 3%, o que significa que a forma de onda da tensão de saída é limpa, contínua e isenta de picos de ruído. Isto cumpre os requisitos de funcionamento de equipamentos muito sensíveis, como frigoríficos, aparelhos de ar condicionado, bombas de água, motores, servidores informáticos e instrumentos médicos.</p>
<p>O inversor de onda senoidal pura distingue-se do inversor de onda senoidal modificada, comum no mercado. O inversor de onda senoidal modificada produz normalmente uma forma de onda de CA em degraus ou quadrada. Embora possa aproximar-se de uma onda senoidal até certo ponto, a forma de onda contém componentes harmónicos significativos. Esta forma de onda pode ser aceitável para cargas resistivas, como lâmpadas incandescentes, mas para equipamentos eletrónicos de precisão com requisitos muito elevados de qualidade de energia, e para cargas indutivas como frigoríficos, máquinas de lavar e aparelhos de ar condicionado com motores ou transformadores, a onda senoidal modificada pode reduzir a eficiência do equipamento, provocar ruído anómalo, aumentar o aquecimento e até encurtar a vida útil ou causar danos diretos. Por exemplo, a corrente de arranque de um frigorífico doméstico pode ser 3 a 7 vezes a potência nominal. Usar um inversor de onda senoidal modificada nestes casos pode não só impedir o arranque, como também danificar o compressor e acelerar o envelhecimento dos componentes internos. O inversor off-grid de onda senoidal pura consegue suportar choques instantâneos e manter o funcionamento estável dos aparelhos elétricos, prolongando a sua vida útil.</p>
<h2>Quais são as aplicações adequadas do inversor solar off-grid de onda senoidal pura?</h2>
<p>O inversor solar off-grid de onda senoidal pura tem sido amplamente usado em muitos setores, respondendo à necessidade urgente de resolver problemas de energia. Em zonas rurais remotas, ilhas, explorações agrícolas e outras áreas sem cobertura da rede, pode converter a energia solar em CA estável para alimentar cargas diárias como iluminação, frigoríficos, equipamentos de comunicação e bombas de água, fornecendo um apoio energético fiável à vida quotidiana e à produção básica. Em países e regiões com redes instáveis, os cortes frequentes de energia tornaram-se um problema grave para casas, empresas e indústrias. O inversor off-grid de onda senoidal pura pode fornecer energia quando a rede falha, garantindo o funcionamento contínuo de frigoríficos, sistemas de vigilância, routers, computadores e equipamentos de ponto de venda, libertando os utilizadores da dependência da rede, reduzindo os custos de eletricidade, melhorando significativamente a comodidade e a estabilidade do negócio e evitando danos nos equipamentos causados por tensão instável.</p>
<p>A seguir, recomendamos os inversores solares off-grid de onda senoidal pura mais vendidos da Xindun Power:</p>
<h2>Inversor solar off-grid de onda senoidal pura da série HFP 1KW-12.3KW</h2>
<p>{img1}</p>
<p>CC 12 V/24 V/48 V para CA 220/230/240 V</p>
<p>Suporta a comutação flexível entre três modos de funcionamento: off-grid, híbrido e on-grid. Com controlador solar MPPT incorporado, pode funcionar sem bateria, reduzindo os custos do sistema.</p>
<h2>Inversor solar off-grid de onda senoidal pura da série HFP-C 4.3KW-12.3KW</h2>
<p>{img2}</p>
<p>CC 24 V/48 V para CA 220/230/240 V</p>
<p>Apresenta um desenho de faixa luminosa RGB com 8 cores personalizáveis; suporta saída CA dupla com a mesma frequência, fase e tensão, permitindo alimentar várias cargas em simultâneo.</p>
<h2>Inversor solar off-grid de onda senoidal pura da série HU 10KW-12KW</h2>
<p>{img3}</p>
<p>CC 48 V para CA 100/105/110/120 V, L1-N-L2 (L1-L2: 200/210/220/240 Vca; L1-N/L2-N: 100/105/110/120 Vca)</p>
<p>Suporta a definição de entrada e saída em fase dividida ou de entrada e saída monofásicas de norma americana; podem funcionar em paralelo até 6 unidades (monofásico e trifásico).</p>
<h2>Inversor solar off-grid de onda senoidal pura da série HP PLUS+ 10KW-12KW</h2>
<p>{img4}</p>
<p>CC 48 V para CA 200 V/208 V/220 V/230 V/240 V</p>
<p>Suporta funcionamento em paralelo, com um máximo de 6 unidades em paralelo monofásico ou trifásico; dispõe de função de definição de carga e descarga por horário de utilização para aproveitar as tarifas de ponta e fora de ponta e poupar custos.</p>
<h2>Inversor solar off-grid de onda senoidal pura da série LU 3KW-12KW</h2>
<p>{img5}</p>
<p>CC 48 V para CA</p>
<p>N-L1: 80 Vca-133 Vca (105 Vca)/85 Vca-138 Vca (110 Vca)</p>
<p>90 Vca-143 Vca (115 Vca)/95 Vca-148 Vca (120 Vca)</p>
<p>L1-N-L2</p>
<p>105 Vca: (L1-L2: 160 Vca~266 Vca, L1-N/L2-N: 80 Vca~133 Vca)</p>
<p>110 Vca: (L1-L2: 170 Vca~276 Vca, L1-N/L2-N: 85 Vca~138 Vca)</p>
<p>115 Vca: (L1-L2: 180 Vca~286 Vca, L1-N/L2-N: 90 Vca~143 Vca)</p>
<p>120 Vca: (L1-L2: 190 Vca~296 Vca, L1-N/L2-N: 95 Vca~148 Vca)</p>
<p>Equipado com funções de entrada e saída em fase dividida ou com definições de entrada em fase dividida e entrada monofásica, responde de forma flexível aos requisitos elétricos nacionais de normas de dupla tensão.</p>
<h2>Inversor solar off-grid de onda senoidal pura da série HDSX 3.2KW-160KW</h2>
<p>{img6}</p>
<p>CC 48/96/192 V/384 V para CA 380 V/400 V</p>
<p>Suporta saída de tensão monofásica e trifásica, tem três entradas e três saídas e consegue tratar cargas trifásicas 100% desequilibradas, sendo adequado a necessidades industriais e comerciais de grande escala.</p>
<h2>Gerador solar de onda senoidal pura da série ESS-Li 300W-10KW</h2>
<p>{img7}</p>
<p>CC 12,8 V/25,6 V/51,2 V para CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Integra inversor, controlador solar MPPT e bateria de lítio, com uma estrutura simples e instalação fácil; dispõe também de várias interfaces de saída plug and play para satisfazer as necessidades de alimentação de várias cargas.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/what-is-the-solar-inverter-time-setting.html",
        "title_en": "What Is the Solar Inverter Time Setting?",
        "title_pt": "O que é a definição de horário do inversor solar?",
        "seo_title_pt": "O que é a definição de horário do inversor solar?",
        "focuskw_pt": "definição de horário do inversor solar",
        "description_pt": (
            "A definição de horário do inversor solar permite definir os períodos de carga, descarga e uso da rede, "
            "para usar a energia solar durante o dia, armazenar energia à noite e recarregar quando o preço da "
            "eletricidade é mais baixo, melhorando a eficiência energética e reduzindo os custos."
        ),
        "body_html": """
<p>Embora muitas regiões do mundo incentivem a instalação de sistemas de inversores solares para gerar eletricidade, alguns clientes comunicaram aos nossos distribuidores que «durante o dia, quando ninguém está em casa, a eletricidade gerada pelos painéis solares é desperdiçada; à noite, quando as pessoas regressam a casa no pico de consumo, não há sol, o que as obriga a pagar tarifas mais elevadas nas horas de ponta». Este é um problema importante que os clientes encontram depois de instalarem inversores solares. Para responder a esta procura do mercado, desenvolvemos especificamente inversores que permitem a carga e a descarga por horário de utilização. Isto deve-se ao facto de a «definição de horário» do inversor não ser uma simples calibração do relógio, mas sim a referência de programação mais fundamental no sistema de gestão de energia (EMS). Determina quando a bateria carrega, descarrega, passa para a rede e dá prioridade à energia solar, afetando diretamente o custo nivelado da eletricidade (LCOE), o estado de funcionamento (SOH) e o retorno do investimento (ROI) do sistema.</p>
<h2>O que é a definição de horário do inversor solar?</h2>
<p>A definição de horário do inversor solar refere-se ao processo de predefinir e ajustar parâmetros de tempo no sistema de controlo do inversor com base nos hábitos de consumo do utilizador, nos padrões locais de radiação solar e nas políticas de preços da eletricidade. Estes parâmetros de tempo não são valores isolados; constituem um «horário» para o funcionamento energético do sistema. Este horário serve de base à decisão inteligente do inversor, orientando o sistema a concluir uma série de comportamentos-chave de gestão de energia, como a carga da bateria, a descarga da bateria, a comutação entre energia solar e rede e a prioridade de fornecimento. É um elo crucial que liga a geração solar, o armazenamento na bateria e o consumo doméstico, determinando diretamente a eficiência global e os benefícios económicos de todo o sistema. Quando o inversor solar é configurado para permitir a carga pela rede/alimentação da carga por horário de utilização, a prioridade de saída passa para SBU (Signal Based Unit), passando para a rede para carregar durante o período de carga definido ou após a sobredescarga da bateria. Se a função de descarga temporizada também estiver ativada, o modo de alimentação do sistema passa para UTI (Unified Usage Instructions), passando para a rede apenas durante o período de carga definido e passando para a alimentação pela bateria durante o período de descarga definido ou quando a rede falha (aplicável apenas ao modo off-grid).</p>
<h2>Porque escolher um inversor solar com função de carga por horário?</h2>
<p>Quais são os benefícios de um inversor solar com capacidade de carga/descarga por horário de utilização? Os utilizadores podem definir diferentes períodos de carga/descarga com base nas tarifas locais de ponta e fora de ponta, garantindo um uso eficiente tanto da rede como da energia solar. Quando a eletricidade da rede é cara, o inversor alimenta a carga a partir da bateria; quando a eletricidade da rede é barata, pode ser usada para alimentar a carga e carregar a bateria, maximizando a poupança nos custos de eletricidade. Os utilizadores podem personalizar a função de carga/descarga por horário de utilização. Por exemplo, definir o «período de carga com prioridade solar» para as 8:00-16:00 pode ser ajustado de acordo com as horas locais de nascer e pôr do sol. Durante este período, o inversor dá automaticamente prioridade à eletricidade gerada pelos painéis solares para carregar a bateria, evitando o problema de «a energia solar ser desperdiçada durante o dia quando ninguém usa eletricidade». Além disso, a definição de horário pode ser combinada com a intensidade da radiação solar. Por exemplo, durante o período de maior insolação e maior geração (10:00-14:00), o inversor pode ser configurado para carregar a bateria à potência máxima, maximizando a eficiência de recolha e armazenamento da energia solar.</p>
<p>Além disso, também protege a bateria durante a carga e a descarga. Por exemplo, definir a hora de corte da carga da bateria para as 16:00 significa que o inversor deixa de carregar a bateria à medida que a geração solar diminui, evitando que a bateria permaneça demasiado tempo num estado de carga ineficiente e evitando uma carga ineficaz. Por outro lado, pode realizar a «descarga temporizada», resolvendo o problema do «consumo de ponta ao fim da tarde». O inversor pode ser configurado para começar a descarregar a bateria às 17:00, hora de ponta em que os utilizadores regressam a casa e usam eletricidade, e para parar a descarga às 22:00. Isto garante que o consumo nas horas de ponta provenha da energia solar armazenada, e não da eletricidade cara da rede, e prolonga eficazmente a vida útil da bateria ao controlar o tempo de descarga para evitar a sobredescarga.</p>
<p>Os inversores solares da Xindun dispõem de função de carga/descarga por definição de horário de utilização, dividida em carga pela rede por horário, alimentação da carga e descarga da bateria.</p>
<p>Função de carga pela rede/alimentação da carga por horário de utilização: o inversor solar tem três períodos personalizáveis, que os utilizadores podem definir livremente entre as 00:00 e as 23:59. Durante estes períodos definidos pelo utilizador, se houver saída de energia solar, esta é usada primeiro. Se não houver saída solar ou se a energia solar for insuficiente, a rede é usada como complemento.</p>
<p>Função de descarga da bateria por horário de utilização: o inversor também tem três períodos personalizáveis, que os utilizadores podem definir livremente entre as 00:00 e as 23:59. Durante estes períodos definidos pelo utilizador, o inversor dá prioridade à inversão da bateria para alimentar a carga. Se a energia da bateria for insuficiente, o inversor passa automaticamente para a rede para garantir o funcionamento estável da carga.</p>
<p>A seguir, recomendamos dois inversores solares Xindun com função de carga/descarga por definição de horário de utilização:</p>
<h2>Inversor solar híbrido da série HU 10KW/12KW</h2>
<p>Tensão da bateria: CC 48 V</p>
<p>Tensão de saída: CA L1-N-L2 (L1-L2: 200/210/220/240 Volt CA; L1-N/L2-N: 100/105/110/120 Volt CA)</p>
<p>Características:</p>
<p>1. Função de carga/descarga por horário de utilização: suporta definições de carga/descarga por horário de utilização, otimizando o uso de energia com base nas tarifas de ponta e fora de ponta para poupar nos custos de eletricidade.</p>
<p>2. Métodos de saída: suporta entrada e saída em fase dividida, ou entrada e saída monofásicas de norma americana, cumprindo as normas elétricas de diferentes regiões.</p>
<p>3. Função de funcionamento em paralelo: pode ligar até 6 inversores, respondendo a necessidades de elevado consumo em sistemas monofásicos e trifásicos.</p>
<p>4. Utilização eficiente da energia solar: controlador solar MPPT incorporado, com tensão máxima de entrada de 500 V, melhorando significativamente a eficiência da geração solar.</p>
<p>5. Alimentação híbrida inteligente: suporta uma alimentação híbrida de energia solar e da rede para alimentar a carga e carregar a bateria, e também pode alimentar a carga quando a bateria não está disponível (funcionamento não paralelo).</p>
<p>6. Seguro e duradouro: as funções de ativação da bateria de lítio e de comunicação BMS garantem a segurança da bateria e prolongam a sua vida útil.</p>
<p>Esquema de ligação em paralelo monofásico:</p>
<p>{img1}</p>
<p>Esquema de ligação em paralelo de fase dividida:</p>
<p>{img2}</p>
<p>Esquema de ligação em paralelo trifásico:</p>
<p>{img3}</p>
<p>Esquema de ligação em paralelo bifásico de fase dividida:</p>
<p>{img4}</p>
<h2>Inversor solar paralelo da série HP PLUS+ 10KW/12KW</h2>
<p>Tensão da bateria: CC 48 V</p>
<p>Tensão de saída: CA 200 V/208 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Poupança de energia: suporta a gestão de carga e descarga por definição de horário de utilização, permitindo um uso flexível da eletricidade com base nas tarifas de ponta e fora de ponta para reduzir os custos.</p>
<p>2. Expansão da capacidade em paralelo: suporta até 6 inversores a funcionar em paralelo, adequado a funcionamento paralelo monofásico ou trifásico.</p>
<p>3. Geração eficiente: controlador solar MPPT incorporado, com entrada solar até 500 V para melhorar a eficiência de utilização da energia solar.</p>
<p>4. Alimentação flexível: suporta alimentação mista de energia solar e da rede, alimentando a carga e carregando a bateria em simultâneo.</p>
<p>5. Funcionamento sem bateria: pode alimentar a carga de forma estável mesmo sem bateria (funcionamento não paralelo).</p>
<p>6. Seguro e fiável: dispõe de ativação da bateria de lítio e suporta comunicação BMS, prolongando a vida útil da bateria.</p>
<p>7. Monitorização remota: suporta vários métodos de comunicação externos, como RS485, WiFi e GPRS, facilitando a monitorização em tempo real do sistema e a gestão unificada.</p>
<p>Paralelo para expandir a potência:</p>
<p>{img5}</p>
<p>Paralelo para obter saída trifásica:</p>
<p>{img6}</p>
<p>Os modelos acima são os inversores solares da Xindun Power com capacidade inteligente de carga e descarga por definição de horário de utilização. Com tecnologia avançada e gestão inteligente de energia, estão entre os inversores solares mais populares do mercado, respondendo às diversas necessidades elétricas de casas e empresas e ajudando os utilizadores a alcançar um uso mais eficiente da energia e custos de eletricidade mais baixos. Enquanto fabricante de inversores solares com 20 anos de experiência, dispomos de uma fábrica moderna com mais de 10 000 metros quadrados, uma equipa profissional de I&amp;D e um sistema completo de assistência pós-venda, o que nos permite fornecer soluções solares personalizadas e benefícios económicos sustentáveis a clientes em todo o mundo.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/how-to-select-the-right-split-phase-power-supply-inverter.html",
        "title_en": "How to Select the Right Split Phase Power Supply Inverter?",
        "title_pt": "Como selecionar o inversor certo de alimentação em fase dividida?",
        "seo_title_pt": "Como selecionar o inversor certo de alimentação em fase dividida?",
        "focuskw_pt": "alimentação em fase dividida",
        "description_pt": (
            "A alimentação em fase dividida refere-se à função de saída em fase dividida do inversor, que pode "
            "fornecer duas tensões em simultâneo, como 110 V/220 V ou 120 V/240 V. É amplamente usada em cargas "
            "residenciais, comerciais pequenas e industriais para responder às necessidades solares de regiões "
            "com normas de dupla tensão em todo o mundo."
        ),
        "body_html": """
<p>Ao conceber sistemas solares off-grid para clientes, verificámos que a principal preocupação não é se a energia solar consegue gerar eletricidade, mas sim se o inversor consegue realmente adaptar-se à rede local e às necessidades da carga. Muitas regiões têm normas de dupla tensão, como o México, o Panamá, a Jamaica, o Brasil, o Peru, as Filipinas, o Equador e a Venezuela. No entanto, muitos inversores no mercado atualmente só suportam uma norma de tensão de saída, não conseguindo satisfazer as necessidades elétricas das regiões com saída de dupla tensão. Por isso, a procura de inversores de alimentação em fase dividida continua a aumentar. Estes inversores podem converter CC em CA simulando a estrutura de dupla tensão da rede local, fornecendo duas tensões de saída diferentes, perfeitamente compatíveis com vários eletrodomésticos e equipamentos industriais, tornando-se a escolha preferida para implementar projetos solares.</p>
<h2>O que é a alimentação em fase dividida?</h2>
<p>A alimentação em fase dividida divide a fase CA única gerada pelo inversor em duas subfases (L1 e L2) com uma diferença de fase de 180°, usando um transformador de fase dividida ou um circuito eletrónico de fase dividida. Tomando como exemplo uma saída comum em fase dividida de 110 V/220 V, o inversor gera primeiro 110 V CA e depois usa a estrutura de fase dividida para gerar 110 V CA com a fase oposta. Quando se tomam as duas extremidades de uma subfase, a tensão de saída é 110 V; quando se tomam as duas subfases, devido às fases opostas, as tensões somam-se, resultando numa saída de 220 V. 110 V é normalmente suficiente para iluminação, televisões, frigoríficos, equipamentos de comunicação e equipamento de escritório, enquanto 220 V é suficiente para equipamentos de elevada potência, como aparelhos de ar condicionado, bombas de poço profundo, termoacumuladores e máquinas de lavar e secar.</p>
<p>A tecnologia de fase dividida elimina a necessidade de dois transformadores separados, alcançando a saída de dupla tensão através de um único circuito. Isto simplifica a estrutura interna do inversor, reduz o tamanho e o peso do equipamento e melhora a eficiência de conversão do inversor. Os inversores de fase dividida da Xindun empregam tecnologia avançada para ajustar em tempo real a estabilidade da tensão de ambas as subfases. Isto garante que ambas as saídas de tensão permanecem estáveis durante flutuações da carga, como o arranque inicial de equipamentos de elevada potência, evitando falhas do equipamento devido a flutuações de tensão. A seguir, recomendamos quatro inversores da Xindun Power que suportam alimentação em fase dividida:</p>
<h2>Inversor de alimentação em fase dividida da série LU</h2>
<p>Potência nominal: 3KW-12KW</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Tensão de saída: CA 110 V/220 Vca ou 120 V/240 V</p>
<p>Características:</p>
<p>1. Suporta entrada e saída de energia em fase dividida, entrada monofásica ou entrada em fase dividida, respondendo às necessidades das zonas com norma de dupla tensão.</p>
<p>2. Controlador solar MPPT de elevada eficiência incorporado opcional.</p>
<p>3. Equipado com um transformador de baixa frequência de elevado desempenho, o que resulta em menor perda de potência e saída de onda senoidal pura de elevada qualidade.</p>
<p>4. Corrente de carga CA ajustável para uma configuração flexível do sistema com base em diferentes capacidades de bateria.</p>
<p>5. Vários modos de funcionamento com definições flexíveis para responder a diferentes cenários de aplicação.</p>
<p>6. Dispõe de interface de comunicação BMS da bateria de lítio, melhorando a capacidade de gestão da bateria e a segurança do sistema.</p>
<p>7. Suporta a ligação de gerador a gasóleo/gasolina para enfrentar ambientes elétricos adversos.</p>
<p>8. Desenho de montagem na parede para instalação fácil, adequado a aplicações domésticas e comerciais pequenas.</p>
<p>Segue-se a ligação do inversor LU de alimentação em fase dividida:</p>
<p>{img1}</p>
<h2>Inversor de alimentação em fase dividida da série HU</h2>
<p>Potência nominal: 10KW-12KW</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Tensão de saída: L1-N-L2 (L1-L2: 200/210/220/240 Volt CA; L1-N/L2-N: 100/105/110/120 Volt CA)</p>
<p>Características:</p>
<p>1. Suporta entrada e saída de energia em fase dividida, ou definições de entrada e saída monofásicas de norma americana, adaptando-se de forma flexível a regiões de dupla tensão.</p>
<p>2. Podem ser ligadas até 6 unidades em paralelo (funcionamento paralelo monofásico ou trifásico), respondendo a diferentes necessidades de potência, desde residenciais até comerciais pequenas.</p>
<p>3. Suporta estratégias de carga e descarga por horário de utilização, aproveitando as tarifas de ponta e fora de ponta para reduzir os custos de eletricidade e aumentar a receita do armazenamento de energia.</p>
<p>4. Desenho de alta frequência, eficiência do inversor até 92%, baixo consumo em vazio, melhorando a eficiência energética global.</p>
<p>5. MPPT incorporado opcional, tensão de entrada solar até 500 V, melhorando a eficiência de utilização da energia solar.</p>
<p>6. Suporta alimentação mista de energia solar e da rede enquanto carrega a bateria em simultâneo, garantindo o funcionamento estável da carga.</p>
<p>7. Pode funcionar com carga mesmo sem baterias, adequado a alguns cenários de alimentação temporária.</p>
<p>8. Suporta ativação da bateria de lítio e comunicação BMS, melhorando a compatibilidade do sistema de bateria de lítio e a segurança de funcionamento.</p>
<p>9. Fornece várias interfaces de comunicação para facilitar a monitorização remota e a gestão do sistema.</p>
<p>Segue-se a ligação do inversor HU de alimentação em fase dividida:</p>
<p>{img2}</p>
<h2>Inversor de alimentação em fase dividida da série LS</h2>
<p>Potência nominal: 1KW-6KW</p>
<p>Tensão da bateria: CC 12/24/48 V</p>
<p>Tensão de saída: CA 110/120/220/230/240 V</p>
<p>Características:</p>
<p>1. Suporta saída de energia em fase dividida de 110/220 V ou 120/240 V, adequado a regiões com norma elétrica de dupla tensão.</p>
<p>2. Emprega um transformador toroidal de elevada eficiência para reduzir a perda de energia e prolongar a vida útil do sistema de baterias.</p>
<p>3. A função incorporada de visualização de códigos de falha permite aos utilizadores localizar rapidamente os problemas e reduzir o tempo de inatividade.</p>
<p>4. Corrente de carga CA ajustável de 0–30 A com vários modos de funcionamento para lidar de forma flexível com tarifas de ponta e fora de ponta e ambientes de rede instáveis.</p>
<p>5. Suporta controlador solar MPPT incorporado, simplificando a cablagem do sistema e poupando espaço de instalação.</p>
<p>6. Capacidade de arranque mais de 3 vezes superior, alimentando facilmente o funcionamento estável de equipamentos com cargas de impacto, como aparelhos de ar condicionado e bombas de água.</p>
<p>7. O desenho de montagem na parede poupa espaço, adequado a instalação e implementação rápidas em ambientes residenciais e comerciais pequenos.</p>
<p>8. Compatível com geradores a gasóleo/gasolina, garantindo fornecimento contínuo em cenários com rede fraca ou off-grid.</p>
<p>Segue-se a ligação do inversor LS de alimentação em fase dividida:</p>
<p>{img3}</p>
<h2>Inversor de alimentação em fase dividida da série WF</h2>
<p>Potência nominal: 15KW-40KW</p>
<p>Tensão da bateria: CC 192 V/240 V/384 V</p>
<p>Tensão de saída: CA 110 V/120 V/220 V/240 V</p>
<p>Características:</p>
<p>1. Emprega um desenho de baixa frequência, com saída de onda senoidal pura para elevada eficiência do inversor, adequado a funcionamento estável de carga a longo prazo.</p>
<p>2. Suporta saída de energia em fase dividida de 110/220 V ou 120/240 V, cumprindo as normas nacionais de saída de dupla tensão.</p>
<p>3. Corrente de carga da rede ajustável de 0–20 A, permitindo aos utilizadores adaptar de forma flexível a configuração do sistema de acordo com a capacidade da bateria e as estratégias de consumo.</p>
<p>4. Dispõe de modos de prioridade da rede e de prioridade do inversor, adaptáveis a tarifas de ponta/vale, redes fracas e cenários off-grid.</p>
<p>5. Compatível com geradores a gasóleo/gasolina, mantendo um fornecimento estável mesmo em zonas remotas, zonas com cortes de energia e zonas com flutuações graves de tensão.</p>
<p>6. O controlador solar MPPT incorporado opcional permite uma carga solar eficiente e reduz o equipamento externo e os custos de cablagem.</p>
<p>7. A visualização incorporada de códigos de falha facilita a identificação rápida de anomalias e melhora a eficiência da manutenção.</p>
<p>8. Suporta comunicação RS485 e monitorização por APP (opcional), permitindo a gestão remota e a visualização em tempo real do estado do sistema.</p>
<p>Segue-se a ligação do inversor WF de alimentação em fase dividida:</p>
<p>{img4}</p>
<h2>Quais são as aplicações adequadas da alimentação em fase dividida?</h2>
<p>A alimentação em fase dividida apresenta uma capacidade única de saída de dupla tensão. É adequada a países e regiões de todo o mundo que suportam normas de dupla tensão, como a América do Norte, a América do Sul e partes da Ásia. Muitos projetos solares são amplamente usados em cenários diversos, incluindo casas, pequenas empresas, zonas remotas, fábricas e agricultura. Em cenários domésticos, pode satisfazer em simultâneo as necessidades de pequenos aparelhos de 110 V/120 V, como iluminação e televisões, e de aparelhos de elevada potência de 220 V/240 V, como aparelhos de ar condicionado e termoacumuladores elétricos, sem necessidade de equipamento adicional de conversão de tensão. Por exemplo, adapta-se perfeitamente ao consumo diário e ao uso sazonal de aparelhos de elevada potência nas casas norte-americanas. Em pequenas empresas, como supermercados e restaurantes, um único inversor de fase dividida pode alimentar a iluminação e os sistemas POS de 110 V/120 V e os equipamentos de refrigeração e cozinha de 220 V/240 V, simplificando o sistema, reduzindo custos e garantindo um funcionamento estável durante o pico de consumo. Um inversor de fase dividida pode fornecer duas tensões em simultâneo num único sistema, eliminando a necessidade de transformadores adicionais e de cablagem complexa, reduzindo os custos de instalação e melhorando a estabilidade do sistema. Enquanto novo tipo de alimentação, é muito apreciado pelo mercado solar. Os nossos inversores de alimentação em fase dividida acumularam uma riqueza de casos de sucesso e foram implementados de forma estável em numerosos projetos solares.</p>
<p>{img5}</p>
<p>A Xindun é um fabricante de inversores solares. Os nossos inversores solares são desenvolvidos de acordo com as normas de tensão globais, incluindo inversores de fase dividida, inversores monofásicos, inversores trifásicos, inversores off-grid e inversores híbridos. Cumprem os requisitos de saída de tensão monofásica, de fase dividida e trifásica. Quer o seu projeto ou negócio precise de inversores com uma única tensão padrão de saída ou de um inversor com saída de tensão multifásica, podemos fornecer soluções solares adequadas a zonas com estruturas de rede complexas. Além disso, podemos fornecer serviços completos de personalização OEM/ODM um a um para satisfazer necessidades específicas dos clientes, cobrindo o mercado solar global.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/which-hybrid-sun-power-inverter-is-best-for-your-sun-power-system.html",
        "title_en": "Which Hybrid Sun Power Inverter Is Best for Your Sun Power System?",
        "title_pt": "Qual inversor híbrido de energia solar é o melhor para o seu sistema solar?",
        "seo_title_pt": "Qual inversor híbrido de energia solar é o melhor para o seu sistema solar?",
        "focuskw_pt": "inversor híbrido solar",
        "description_pt": (
            "O inversor híbrido de energia solar fornece soluções eficientes e fiáveis de geração solar para casas, "
            "empresas e sistemas off-grid em todo o mundo, com uma eficiência de conversão até 94%."
        ),
        "body_html": """
<p>Nos últimos anos, com o avanço contínuo da tecnologia solar e a adoção generalizada da geração de energia solar, cada vez mais empresas e casas escolhem construir sistemas de energia solar. O inversor de energia solar, enquanto componente central do sistema solar, converte a eletricidade CC gerada pelos painéis solares em CA adequada ao uso doméstico e empresarial. A eficiência do inversor determina diretamente a taxa de utilização da energia solar. Inversores ineficientes provocam perdas significativas de energia durante a conversão, reduzindo de forma significativa o benefício real mesmo com painéis de elevado desempenho. O inversor de energia solar também afeta a estabilidade e a flexibilidade do sistema, determinando se o sistema solar consegue enfrentar cortes de energia e fornecer energia estável. É por isso que escolher o inversor de energia solar certo é crucial para qualquer sistema solar.</p>
<h2>O que é o inversor híbrido de energia solar?</h2>
<p>O inversor híbrido de energia solar pode gerir em simultâneo a energia solar, a bateria, a rede ou geradores, alcançando um controlo unificado da geração, do armazenamento e do fornecimento, e garantindo o funcionamento contínuo do sistema independentemente da disponibilidade da rede.</p>
<p>Como funciona o inversor híbrido de energia solar? Durante as horas diurnas com sol abundante, o inversor dá prioridade à geração solar para alimentar as cargas de uma casa ou empresa, satisfazendo a procura imediata de eletricidade. Quando a geração excede o consumo da carga, o excedente de energia é automaticamente desviado para a bateria para armazenamento, evitando o desperdício de energia. À noite ou em dias nublados, o inversor muda automaticamente o modo de alimentação, dando prioridade à energia da bateria. Quando a carga da bateria está baixa, passa suavemente para a rede para garantir a continuidade do fornecimento. Mais importante ainda, em caso de emergência como um corte da rede, o inversor híbrido solar pode passar rapidamente para o modo off-grid, dependendo apenas da bateria e dos painéis solares para garantir o funcionamento normal de cargas críticas como frigoríficos, iluminação e equipamentos de comunicação.</p>
<h2>Porque são os inversores híbridos de energia solar da Xindun a melhor escolha para o sistema solar?</h2>
<p>Os inversores híbridos de energia solar das séries HU (10KW-12KW), HFP (1KW-12.3KW), HFP-S (3.3KW-4.3KW), HFP-C (4.3KW-12.3KW), HFP-E (3.3KW-12.3KW) e HP PLUS+ (5KW-12KW) da Xindun utilizam um desenho de alta frequência e saída de onda senoidal pura, oferecendo elevada densidade de potência, dimensão compacta e elevada eficiência global. Com uma eficiência de conversão do inversor até 94% e uma frequência de saída de 50 Hz/60 Hz, podem responder às necessidades de redes de diferentes regiões e garantir o funcionamento estável e fiável da carga. Dispõem de um desenho de armazenamento de energia bidirecional, permitindo o fluxo de energia nos dois sentidos. Durante os períodos de espera, tanto a energia solar como a da rede podem ser usadas para carregar a bateria. Oferecem também três modos de funcionamento flexíveis: off-grid, on-grid e híbrido. Podem ainda funcionar normalmente sem bateria, reduzindo os custos do sistema e sendo adequados a utilizadores com um orçamento inicial baixo. Dispõem de controlador solar MPPT incorporado com uma gama ultralarga de tensão de entrada e saída de 30 V-500 Vcc, melhorando eficazmente a eficiência da geração solar. Dispõem também de definições de prioridade de saída e de carga, permitindo aos utilizadores personalizá-las com base nas necessidades reais, otimizando a distribuição de energia e aumentando ainda mais a rentabilidade do sistema. Dispõem ainda de comunicação BMS da bateria de lítio para monitorização em tempo real do estado e dos dados da bateria, prolongando eficazmente a vida útil da bateria e reduzindo os riscos de manutenção. Então, quais são as diferenças entre estes modelos?</p>
<p>O inversor híbrido de energia solar da série HFP-S é uma versão melhorada e otimizada do HFP. Apresenta um desenho de saída CA dupla: uma saída principal e uma saída secundária. Estas duas saídas têm a mesma tensão, frequência e fase, permitindo uma gestão inteligente da carga.</p>
<p>Os utilizadores podem ativar ou desativar de forma flexível a função inteligente de saída dupla de acordo com as suas necessidades.</p>
<p>Quando a função inteligente de saída dupla está desativada (predefinição), tanto a saída principal como a secundária podem alimentar cargas normalmente. Desde que a potência total das duas saídas não exceda a potência nominal do inversor, o sistema funciona de forma segura e estável.</p>
<p>Quando a função inteligente de saída dupla está ativada:</p>
<p>1. Quando a tensão da bateria permanece no intervalo normal, tanto a saída principal como a secundária podem alimentar cargas normalmente. A potência total das duas saídas não deve exceder a potência nominal do inversor.</p>
<p>2. Quando a tensão da bateria desce até à definição de tensão de corte principal, a saída principal desliga-se imediatamente, limitando a potência máxima da carga da saída secundária a 30% da potência nominal do inversor.</p>
<p>3. Quando a tensão da bateria regressa à definição de tensão de recuperação principal, a saída principal retoma automaticamente o fornecimento.</p>
<p>4. Se a saída principal estiver cortada e a rede estiver ligada (ou seja, em estado de funcionamento pela rede), a saída principal retoma automaticamente para garantir um fornecimento contínuo.</p>
<p>{img1}</p>
<p>A série HFP-C é um inversor híbrido de energia solar que melhora ainda mais as séries HFP e HFP-S. Também suporta saídas CA duplas e pode alimentar e carregar duas cargas em simultâneo, oferecendo aos utilizadores soluções de gestão de energia mais flexíveis. Apresenta também um desenho elegante de faixa LED em anel RGB que oferece uma experiência visual rica. Os utilizadores podem ajustar livremente a cor, o brilho, a velocidade e os efeitos de visualização da faixa luminosa, com oito cores disponíveis: azul, verde, azul-claro, rosa, amarelo, roxo, laranja e branco-azulado. Quer seja usado em casas, empresas ou espaços públicos, o inversor não só garante uma saída de energia estável, como também melhora a experiência global e o ambiente através do seu desenho luminoso estético.</p>
<p>{img2}</p>
<p>O inversor híbrido de energia solar da série HFP-E também suporta saídas CA duplas, oferecendo aos utilizadores uma gestão flexível da carga e capacidade de alimentação dupla. O HFP-E oferece uma experiência de utilização inovadora com um painel de controlo remoto destacável. Embora o painel de visualização venha montado de fábrica no inversor, pode ser retirado e reinstalado num local mais conveniente para monitorização e operação remotas, de acordo com os requisitos de instalação.</p>
<p>O painel liga-se ao inversor através de um cabo Ethernet padrão, suportando distâncias até 20 metros (é necessário um cabo Ethernet fornecido pelo utilizador), permitindo uma cablagem flexível e um controlo remoto conveniente. De notar que a interface de comunicação BMS se encontra no inversor, enquanto a comunicação externa e o registador de dados WiFi se encontram no painel de visualização. Isto não só aumenta a flexibilidade do sistema, como também permite a monitorização em tempo real do estado de funcionamento do inversor, respondendo às necessidades de cenários diversos.</p>
<p>{img3}</p>
<p>O inversor híbrido de energia solar da série HP PLUS+ tem a função de funcionamento em paralelo, que pode ser monofásico ou trifásico. O inversor de 5 kW pode suportar até 9 funcionamentos em paralelo, e os inversores de 10 kW e 12 kW podem suportar até 6 funcionamentos em paralelo. Além disso, esta gama de potência também suporta definições de carga e descarga por horário, o que permite aproveitar eficazmente as diferenças de preço da eletricidade e carregar e descarregar nos períodos de ponta e fora de ponta, ajudando os utilizadores a poupar nos custos de eletricidade; pode responder às necessidades de expansão do sistema em diferentes fases dos projetos solares.</p>
<p>O funcionamento em paralelo suporta saída monofásica</p>
<p>{img4}</p>
<p>O funcionamento em paralelo suporta saída trifásica</p>
<p>{img5}</p>
<p>Os inversores híbridos de energia solar da série HU suportam entrada e saída de tensão em fase dividida, entrada ou saída de tensão monofásica de norma americana, e podem ser configurados de forma flexível para cumprir as normas da rede regional e os requisitos da carga. Dispõem também de funcionamento em paralelo, suportando até seis unidades (monofásico ou trifásico), expandindo facilmente a capacidade do sistema. Suportam ainda definições de carga e descarga por horário do dia, permitindo aos utilizadores ajustar de forma flexível as estratégias de carga e descarga da bateria com base nas tarifas de ponta e fora de ponta, reduzindo eficazmente os custos de eletricidade. Isto não só melhora a economia do sistema, como também traz benefícios substanciais a longo prazo aos utilizadores comerciais e industriais, otimizando a eficiência energética.</p>
<p>Paralelo para expandir a potência</p>
<p>{img6}</p>
<p>Paralelo para obter saída em fase dividida</p>
<p>{img7}</p>
<p>Paralelo para obter saída trifásica</p>
<p>{img8}</p>
<h2>Em que cenários são adequados os inversores híbridos de energia solar?</h2>
<p>O inversor híbrido de energia solar da Xindun é amplamente usado em vários cenários, incluindo casas, empresas e indústrias. Nas casas, combina a energia solar autogerada com o armazenamento na bateria, garantindo um fornecimento estável de dia e de noite e fornecendo também energia ininterrupta durante os cortes, assegurando a segurança quotidiana. Em ambientes comerciais e industriais, os inversores híbridos de energia solar oferecem modos de funcionamento flexíveis e regulação inteligente para reduzir os custos de eletricidade. Podem aproveitar a maior diferença de preço ponta-vale no consumo comercial, usando a programação do armazenamento de energia para carregar nas horas fora de ponta e descarregar nas horas de ponta, reduzindo significativamente as faturas de eletricidade das empresas. Além disso, podem manter o funcionamento dos equipamentos durante flutuações ou cortes da rede, garantindo a continuidade da produção e do negócio. Em zonas remotas ou com redes instáveis, os inversores híbridos podem funcionar de forma independente em off-grid e servir como fontes de energia de reserva, fornecendo energia fiável a estações de base de comunicações, instalações rurais e resorts. O nosso inversor híbrido solar é adequado às necessidades energéticas de regiões diversas em todo o mundo, fornecendo um apoio energético de elevada qualidade e eliminando a preocupação com cortes de energia mesmo em condições elétricas adversas.</p>
<p>{img9}</p>
<h2>Porque escolher o inversor híbrido de energia solar da Xindun?</h2>
<p>A Xindun é líder na indústria de inversores de energia solar, com mais de 20 anos de experiência a fornecer produtos e soluções de elevada qualidade para eletrificação e aplicações off-grid em todo o mundo. Operamos uma unidade de produção moderna com mais de 12 000 metros quadrados e 12 linhas de produção semiautomáticas. Com 18 anos de experiência estratégica de exportação em regiões-chave, incluindo a Ásia, África e a América Latina, os inversores híbridos de energia solar da Xindun são instalados com sucesso todos os anos em mais de 100 000 unidades. Damos prioridade às preocupações e ao feedback dos clientes, compreendemos as necessidades do mercado e garantimos uma melhoria contínua. A Xindun fornece soluções solares abrangentes e potentes para aplicações residenciais e comerciais, contribuindo para um futuro energético sustentável.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/what-can-a-2-5kw-inverter-run.html",
        "title_en": "What Can a 2 5KW Inverter Run?",
        "title_pt": "O que pode alimentar um inversor de 25 kW?",
        "seo_title_pt": "O que pode alimentar um inversor de 25 kW?",
        "focuskw_pt": "inversor de 25 kW",
        "description_pt": (
            "Este artigo explica a definição de um inversor de 25 kW, os tipos de carga que pode alimentar e as "
            "suas aplicações em diferentes cenários. Também recomenda o inversor de 25 kW mais popular da Xindun, "
            "fornecendo orientação a distribuidores e empreiteiros de projetos."
        ),
        "body_html": """
<p>A potência do inversor é um dos fatores que os clientes consideram ao comprar um inversor. Muitos distribuidores comunicaram dúvidas sobre a compra de inversores: que potência é adequada? Um inversor de 25 kW é suficiente? Consegue alimentar a carga? Surgirão problemas no projeto se for selecionada a potência errada? A Xindun vai responder a estas perguntas dos clientes.</p>
<p>Muitos clientes confundem frequentemente 25 kW com 2,5 kW. Este artigo aprofunda a versão de 25 kW, mas também oferecemos inversores de baixa potência de 2,5 kW nas séries HFP, LF, DF, LS, ESS-Li e ESS. O inversor de 25 kW é um dispositivo de conversão de energia com uma saída nominal de 25 kW. Converte principalmente a CC gerada pelos painéis solares e pela bateria em CA que corresponde à tensão e à frequência da rede, fornecendo uma alimentação estável às cargas. O uso correto do inversor de 25 kW garante o funcionamento do sistema e pode alimentar várias cargas comerciais e industriais de pequena e média dimensão, como duas bombas de água de 5 kW, cinco congeladores ou frigoríficos de 1 kW, dois aparelhos de ar condicionado de 3 kW e quatro aparelhos auxiliares, como iluminação, ventoinha e televisão. A potência total de todos estes dispositivos é de cerca de 25 kW. Durante o funcionamento, cargas indutivas como bombas e motores podem gerar 2 a 3 vezes a sua potência de pico no arranque. No entanto, o inversor de 25 kW tem capacidade de arranque suficiente para garantir o arranque suave do equipamento e o funcionamento estável sem disparos nem falta de energia.</p>
<p>No entanto, se a carga exceder 25 kW, por exemplo quando vários motores de elevada potência ou compressores de ar funcionam em simultâneo, a potência total excede a saída nominal do inversor e este não conseguirá fornecer energia suficiente. Durante um curto período, o equipamento pode não arrancar ou o inversor pode entrar em estado de proteção. O funcionamento prolongado em sobrecarga pode até acionar a proteção contra sobrecarga, encurtar a vida útil ou provocar disparos frequentes do sistema. Por isso, ao selecionar a potência do inversor, é importante escolher a adequada com base na dimensão da carga. Seguem-se três inversores de 25 kW mais vendidos da Xindun recomendados.</p>
<p>Seguem-se os inversores solares de 25 kW recomendados pela Xindun:</p>
<h2>Inversor de 25 kW da série WD</h2>
<p>{img1}</p>
<p>Tensão da bateria: CC 240 V</p>
<p>Saída: CA 110 V/120 V/220 V/240 V</p>
<p>Características:</p>
<p>1. Saída de energia eficiente e estável: utilizando um desenho comercial de baixa frequência, fornece saída de onda senoidal pura e inversão de elevada eficiência, garantindo um funcionamento seguro e estável sem o risco de flutuações de energia danificarem cargas delicadas.</p>
<p>2. Monitorização em tempo real e resolução de problemas: uma nova função de consulta de códigos de falha permite aos utilizadores monitorizar o estado de funcionamento do dispositivo em qualquer momento, localizar rapidamente os problemas e reduzir o tempo de inatividade.</p>
<p>3. Estratégia inteligente de alimentação: suporta os modos de prioridade da rede e de prioridade do inversor, garantindo a alimentação ótima tanto para projetos comerciais e industriais como para cenários off-grid, minimizando o risco de cortes de energia.</p>
<p>4. Gestão flexível da bateria: a corrente de carga da rede ajustável (0-20 A) permite aos utilizadores configurar de forma flexível a capacidade da bateria com base nos requisitos do projeto, otimizando os custos de investimento e as soluções de armazenamento de energia.</p>
<p>5. Adaptabilidade a ambientes elétricos complexos: suporta entrada de gerador a gasóleo ou gasolina, garantindo a entrega suave do projeto em ambientes remotos ou com energia instável.</p>
<p>6. Comunicação inteligente e gestão remota: interface RS485 opcional ou APP de telemóvel para alcançar monitorização e gestão remotas, tornando a operação e a manutenção mais fáceis e eficientes.</p>
<h2>Inversor de 25 kW da série WF</h2>
<p>{img2}</p>
<p>Tensão da bateria: CC 240 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Alimentação multimodo: suporta três modos de funcionamento: prioridade da alimentação CA, prioridade do inversor e modo de poupança de energia, com comutação inteligente para diferentes cenários, melhorando a fiabilidade do sistema e a poupança de energia.</p>
<p>2. Corrente de carga ajustável: a corrente de carga CA pode ser definida de forma flexível entre 0 e 20 A, permitindo otimizar a solução de armazenamento de energia com base na capacidade da bateria e nos requisitos do projeto.</p>
<p>3. Tecnologia de inversor de frequência de rede, estável e eficiente: utilizando um desenho avançado de frequência de rede, fornece uma saída estável de onda senoidal pura, garantindo o funcionamento seguro de vários equipamentos industriais e comerciais.</p>
<p>4. Compatível com geradores a gasóleo e gasolina: permite um funcionamento estável em sistemas elétricos complexos ou zonas remotas, garantindo um fornecimento contínuo.</p>
<p>5. Controlador solar opcional: um controlador MPPT incorporado opcional permite uma carga solar eficiente, melhorando a utilização da geração solar e reduzindo os custos de funcionamento.</p>
<p>6. Monitorização remota: suporta interface de comunicação RS485 ou aplicação móvel (opcional), permitindo a monitorização em tempo real do estado e dos dados do inversor para uma gestão inteligente.</p>
<p>7. Localização rápida de falhas: uma nova função de visualização de códigos de falha facilita a monitorização em tempo real e a resolução de problemas, reduzindo o tempo de inatividade e os custos de manutenção.</p>
<h2>Inversor de 25 kW da série HDSX</h2>
<p>{img3}</p>
<p>Tensão da bateria: CC 96 V/192 V</p>
<p>Saída: CA 380 V/400 V</p>
<p>Características:</p>
<p>1. Entrada de bateria amplamente adaptável e saída multitensão: suporta entrada de baixa tensão da bateria e é compatível com várias configurações de bateria. Dispõe também de funcionalidade de três entradas e três saídas, permitindo a comutação flexível entre saída de tensão monofásica e trifásica para responder a requisitos diversos de projeto.</p>
<p>2. Integração solar eficiente: um controlador solar PWM ou MPPT incorporado melhora a eficiência da geração solar e reduz os custos de funcionamento.</p>
<p>3. Gama ultralarga de tensão de entrada: capaz de lidar com ambientes de rede adversos, funciona de forma estável mesmo com grandes flutuações de tensão, reduzindo o risco de inatividade.</p>
<p>4. Forte capacidade de carga trifásica desequilibrada: aciona de forma estável cargas trifásicas desequilibradas, dispõe de capacidade de potência de pico tripla e produz onda senoidal pura, garantindo o arranque suave de equipamentos industriais e comerciais.</p>
<p>5. Monitorização remota e suporte de várias interfaces: suporta várias interfaces de comunicação opcionais, incluindo RS485 ou aplicação móvel (Wi-Fi/GPRS), permitindo a monitorização remota e a O&amp;M inteligente, melhorando a eficiência da gestão.</p>
<p>6. Carga flexível pela rede: a corrente de carga da rede é ajustável de 0 a 45 A, permitindo aos utilizadores configurá-la de forma flexível com base na capacidade da bateria e nos requisitos do projeto para otimizar as soluções de armazenamento de energia.</p>
<h2>Onde pode ser usado um inversor de 25 kW?</h2>
<p>A potência nominal de 25 kW situa-se na gama de média a elevada potência, evitando as limitações de inversores mais pequenos como 5 kW e 10 kW, que não conseguem alimentar cargas médias a grandes, e evitando também os problemas de potência excessiva e custo elevado de inversores ultragrandes como 50 kW e 100 kW. Isto torna-o uma correspondência perfeita para as necessidades energéticas centrais de vários cenários de aplicação principais. Quer se trate do consumo diário de equipamentos de produção industrial e comercial de pequena e média dimensão, de grandes espaços comerciais, do funcionamento com carga elevada de sistemas solares domésticos ou da alimentação temporária de projetos no exterior, o inversor de 25 kW pode satisfazer as necessidades estáveis de energia de vários cenários. É principalmente adequado a projetos com uma área de telhado de cerca de 150-250 metros quadrados e uma capacidade instalada de cerca de 20-30 kW. As aplicações comuns incluem telhados de fábricas ou oficinas, que podem fornecer energia parcial para equipamentos de produção e reduzir as despesas de eletricidade das empresas. É adequado a fábricas de manufatura com cargas elétricas estáveis; também é adequado a telhados de edifícios comerciais como supermercados, centros comerciais e edifícios de escritórios, que podem alcançar o autoconsumo e melhorar a eficiência de utilização da energia solar; também pode ser usado em centros de logística e armazenamento. Estes locais têm normalmente grandes telhados planos e uma procura contínua de eletricidade para iluminação, funcionamento de equipamentos, etc., e o sistema solar associado a este inversor é altamente adaptável. Da mesma forma, também é adequado a aplicações em grandes zonas residenciais para alimentar cargas domésticas. É amplamente usado na indústria, no comércio, na habitação, etc., fornecendo um apoio energético estável a projetos importantes. A Xindun também acumulou uma riqueza de casos de aplicação bem-sucedidos, como se mostra na figura abaixo:</p>
<p>{img4}</p>
<h2>Sobre nós - Xindun Power</h2>
<p>Fundada em 2006, a Xindun opera uma unidade de produção moderna com mais de 12 000 metros quadrados em Foshan, na China. Com 12 linhas de produção modernas e uma produção mensal de 5 000 unidades, especializamo-nos na produção de inversores há mais de 20 anos. Os nossos inversores vão de 300 W a 160 kW, incluindo inversores off-grid, inversores híbridos, inversores de alta frequência/baixa frequência e inversores monofásicos, de fase dividida e trifásicos. Estes produtos são adequados a vários cenários de procura de energia, incluindo energia solar doméstica, armazenamento de energia comercial e industrial, projetos no exterior e alimentação de emergência. Fornecemos inversores a mais de 100 países em todo o mundo, oferecendo a qualidade e o preço mais competitivos.</p>
<p>Empresa Xindun Power:</p>
<p>{img5}</p>
<p>Oficina da Xindun Power:</p>
<p>{img6}</p>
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
