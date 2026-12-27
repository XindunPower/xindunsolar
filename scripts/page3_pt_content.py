#!/usr/bin/env python3
"""Portuguese reader-facing copy for xindun-power news page 3.

Listing: https://www.xindun-power.com/news/3.html
The WordPress title is already the page H1; do not prepend an 18pt title in the body.
Featured images stay out of the body. Extra images use {img1}, {img2}, ...
"""

from __future__ import annotations

import re

ARTICLES = [
    {
        "source_url": "https://www.xindun-power.com/faq/what-can-a-5000-watt-power-converter-run.html",
        "title_en": "What Can a 5000 Watt Power Converter Run?",
        "title_pt": "O que um conversor de 5000 watts pode alimentar?",
        "seo_title_pt": "O que um conversor de 5000 watts pode alimentar?",
        "focuskw_pt": "conversor de 5000 watts",
        "description_pt": (
            "O conversor de 5000 watts é um equipamento de alimentação CA com potência nominal de saída de 5000 watts. "
            "Ele opera de forma estável com cargas de média e baixa potência e é adequado para residências, "
            "pequenas empresas e outras aplicações."
        ),
        "body_html": """
<p>Muitos atacadistas nos relataram que vários clientes querem comprar um sistema de energia solar, mas não têm certeza da potência adequada do conversor. Escolher um conversor subdimensionado não alimentará aparelhos de alta potência, reduzindo significativamente a praticidade do sistema; escolher um conversor superdimensionado resultará em custos desperdiçados e perdas de energia. A chave para determinar a potência do conversor é definir com clareza a sua necessidade real de eletricidade. O conversor de 5000 watts é um ponto comum de dúvida para muitos clientes. Hoje, a Xindun Power fará uma análise detalhada do conversor de 5000 watts no artigo a seguir.</p>
<h2>O que é um conversor de 5000 watts?</h2>
<p>O conversor de 5000 watts refere-se a um dispositivo com potência nominal de saída de 5000 watts, capaz de fornecer onda senoidal pura e uma conversão de energia CA contínua e estável.</p>
<p>5000 watts não é apenas um número teórico: significa que, em operação contínua, o conversor pode sustentar de forma estável cargas cuja potência total não ultrapasse 5000 watts. Isso cobre perfeitamente as necessidades centrais de energia da maioria das residências e de pequenos ambientes comerciais. Nosso conversor de 5000 watts também possui forte capacidade de carga instantânea, lidando com facilidade com os grandes picos de corrente gerados na partida de uma carga e garantindo uma inicialização suave e segura.</p>
<h2>O que um conversor de 5000 watts pode alimentar?</h2>
<p>A potente saída do conversor de 5000 watts lida com facilidade com diversas cargas de média e baixa potência, cobrindo de forma abrangente desde o uso doméstico diário de eletricidade até o trabalho ao ar livre e as operações de pequenos negócios. Por exemplo, uma carga residencial típica pode sustentar de forma estável um ar-condicionado de 1,5 HP (cerca de 1200–1800 watts), 1 geladeira (150–300 watts), 1 micro-ondas ou panela de arroz (800–1200 watts) e cargas básicas como iluminação, televisores e roteadores (300–500 watts). A potência total de operação costuma ficar entre 3500 e 4500 watts, ainda dentro de uma faixa segura. Dispositivos com motores ou compressores, como ar-condicionados e geladeiras, costumam gerar 2 a 3 vezes a potência instantânea na partida. Recomendamos manter a carga contínua em cerca de 70%–80% da potência nominal, para garantir que o conversor de 5000 watts permaneça estável e seguro durante a operação de longo prazo.</p>
<h2>Onde o conversor de 5000 watts é adequado para aplicação?</h2>
<p>O conversor de 5000 watts pode formar um sistema independente de alimentação com painel solar, controlador solar e bateria, fornecendo energia contínua e garantindo o funcionamento normal das cargas em ambientes off-grid. É amplamente usado em residências, pequenas empresas e outros locais. O conversor de 5000 watts costuma atender às necessidades centrais de energia da vida doméstica diária, incluindo iluminação, televisão, ar-condicionado e eletrodomésticos de cozinha. Quando a rede elétrica está instável ou o preço da eletricidade é alto, ele pode servir como fonte de energia de backup, garantindo que a família mantenha a vida normal durante quedas de energia ou racionamento.</p>
<p>Para pequenas empresas, em comparação com um conversor de alta potência, o conversor de 5000 watts oferece maior controle sobre o investimento em equipamentos, as condições de instalação e a complexidade do sistema, e pode sustentar de forma estável as necessidades centrais de energia da maioria dos pequenos negócios. Por exemplo, pequenas lojas, escritórios, clínicas ou pontos de atendimento costumam concentrar as cargas principais em sistemas de iluminação, computadores e equipamentos de escritório, monitoramento de segurança, sistemas de ponto de venda e alguns equipamentos de refrigeração ou ventilação. A estrutura de potência desses cenários é altamente compatível com a capacidade de saída do conversor de 5000 watts.</p>
<p>Se você não tiver certeza de que o conversor de 5000 watts é adequado ao ambiente do seu projeto, a equipe da Xindun Power pode oferecer orientação especializada.</p>
<h2>Como escolher um conversor de 5000 watts?</h2>
<p>O conversor de 5000 watts não é adequado a todas as cargas. Ao comprar um conversor de energia solar, é preciso selecionar um conversor cuja potência corresponda às necessidades reais de carga e aos hábitos de consumo de eletricidade. Com base em diferentes demandas de mercado, a Xindun Power oferece vários conversores de 5000 watts com estruturas e funções distintas.</p>
<p><strong>Conversor de 5000 watts da série HFP</strong></p>
<p>{img1}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA 220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Suporta vários modos de operação, incluindo off-grid, on-grid e híbrido, adaptando-se a diferentes requisitos do ambiente elétrico.</p>
<p>2. Suporta comunicação BMS com bateria de lítio para monitoramento em tempo real do estado da bateria, melhorando a segurança e a confiabilidade do sistema.</p>
<p>3. Controlador solar MPPT integrado, com tensão de entrada FV tão baixa quanto 40 Vcc, aproveitando com eficiência a geração solar.</p>
<p>4. Função de gerenciamento bidirecional de armazenamento de energia, controlando com flexibilidade o fluxo bidirecional de energia e permitindo o carregamento simultâneo da bateria pela energia fotovoltaica e pela rede.</p>
<p>5. Design de alta frequência, estabilidade de onda senoidal pura e alta eficiência de conversão do inversor.</p>
<p>6. Função de gerenciamento de prioridade de carga, alocando de forma racional a sequência de carregamento em diferentes condições para otimizar a vida útil da bateria.</p>
<p>7. Oferece função configurável de prioridade de saída, permitindo selecionar alimentação pela rede, FV ou bateria conforme a necessidade real.</p>
<p>8. Suporta modo de operação sem bateria, utilizando diretamente a energia FV e da rede para alimentar a carga e reduzindo o investimento inicial do sistema.</p>
<p><strong>Conversor de 5000 watts da série LU</strong></p>
<p>{img2}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: N-L1: 80 VCA-133 VCA (105 VCA)/85 VCA-138 VCA (110 VCA)</p>
<p>90 VCA-143 VCA (115 VCA)/95 VCA-148 VCA (120 VCA)</p>
<p>L1-N-L2</p>
<p>105 VCA: (L1-L2: 160 VCA~266 VCA, L1-N/L2-N: 80 VCA~133 VCA)</p>
<p>110 VCA: (L1-L2: 170 VCA~276 VCA, L1-N/L2-N: 85 VCA~138 VCA)</p>
<p>115 VCA: (L1-L2: 180 VCA~286 VCA, L1-N/L2-N: 90 VCA~143 VCA)</p>
<p>120 VCA: (L1-L2: 190 VCA~296 VCA, L1-N/L2-N: 95 VCA~148 VCA)</p>
<p>Características:</p>
<p>1. Suporta entrada de fase dividida e saída de fase dividida, e pode ser configurado para modo de entrada de fase dividida ou monofásica, adaptando-se a diferentes padrões de rede e demandas de energia.</p>
<p>2. Compatível com geradores a diesel ou gasolina, mantendo o fornecimento contínuo mesmo em ambientes elétricos complexos ou instáveis.</p>
<p>3. Controlador solar MPPT integrado opcional para carregamento solar eficiente.</p>
<p>4. Utiliza design de alta frequência, com forte adaptabilidade de carga e saída CA estável em onda senoidal pura, garantindo a operação segura dos equipamentos.</p>
<p>5. Adota design de estrutura para montagem na parede, facilitando a instalação, ocupando pouco espaço e sendo adequado a vários cenários de aplicação.</p>
<p>6. Corrente de carga da rede ajustável, permitindo o dimensionamento adequado conforme diferentes capacidades de bateria e aumentando a flexibilidade da configuração do sistema.</p>
<p>7. Controlador solar MPPT integrado opcional para carregamento solar eficiente.</p>
<p><strong>Conversor de 5000 watts da série WF</strong></p>
<p>{img3}</p>
<p>Tensão da bateria: CC 48 V/96 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Oferece dois modos de operação: prioridade da rede ou prioridade do conversor, aumentando o controle das estratégias de consumo de energia.</p>
<p>2. A corrente de carga da rede é ajustável na faixa de 0–20 A, otimizando o dimensionamento com base na carga real e na configuração da bateria.</p>
<p>3. Suporta controlador solar MPPT integrado opcional para melhorar a eficiência de aproveitamento da energia solar.</p>
<p>4. Acrescenta funções de exibição e consulta de códigos de falha para ajudar os usuários a determinar rapidamente o estado de operação, melhorando a eficiência de manutenção e de diagnóstico.</p>
<p>5. Suporta interface de comunicação RS485 e aplicativo móvel (opcional) para gerenciamento remoto e visualização de dados da operação do equipamento.</p>
<p>6. Compatível com geradores a diesel e gasolina, permitindo operação estável em condições elétricas complexas ou extremas.</p>
<p><strong>Conversor de 5000 watts da série LF</strong></p>
<p>{img4}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Inclui função de consulta de códigos de falha, permitindo que os usuários compreendam rapidamente as condições de operação do equipamento e realizem o diagnóstico de manutenção.</p>
<p>2. Suporta configuração flexível da corrente de carga da rede na faixa de 0–30 A, permitindo selecionar diferentes modos de operação conforme a necessidade real e melhorando a adaptabilidade do sistema.</p>
<p>3. Atende às necessidades de aplicação industrial e residencial, adotando design de estrutura para montagem na parede, com instalação flexível e uso conveniente.</p>
<p>4. Possui forte capacidade de partida instantânea, com potência de pico superior a 3 vezes a potência nominal, além de vários mecanismos de proteção automática para garantir operação estável de longo prazo.</p>
<p>5. Compatível com conexão a geradores a diesel ou gasolina, garantindo fornecimento contínuo mesmo em condições de rede instável ou ambientes adversos.</p>
<p><strong>Gerador solar de 5000 watts da série ESS-Li</strong></p>
<p>{img5}</p>
<p>Tensão da bateria: CC 51,2 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Com design tudo-em-um, o controlador solar MPPT, o inversor e a bateria de lítio são combinados em um único dispositivo, simplificando o processo de instalação e reduzindo o tempo de implantação.</p>
<p>2. O design compacto e esteticamente agradável equilibra praticidade e estilo, com várias interfaces de saída, incluindo USB, portas CC e tomadas CA, para atender às necessidades de carga de diversas cargas.</p>
<p>3. Equipado com vários mecanismos de proteção de segurança, incluindo proteção contra sobretensão, sobretemperatura e sobrecarga, e suporte à comunicação com o BMS da bateria, garantindo de forma abrangente a operação segura do sistema e da bateria.</p>
<p>4. Suporta monitoramento remoto via Wi-Fi ou aplicativo móvel, permitindo visualizar e gerenciar em tempo real o estado de operação do sistema.</p>
<p>5. Pode gerar eletricidade por energia solar, rede elétrica ou geradores a diesel/gasolina, adaptando-se a vários métodos de alimentação.</p>
<p><strong>Gerador solar de 5000 watts da série ESS</strong></p>
<p>{img6}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Integra inversor, bateria de chumbo-ácido e controlador solar PWM em uma única unidade, dispensando instalação complexa.</p>
<p>2. Oferece até 3 vezes a capacidade de carga instantânea, lidando com facilidade com partidas de cargas motorizadas e proporcionando desempenho geral de carga mais robusto.</p>
<p>3. Configuração flexível de vários modos de operação: prioridade CA, modo de economia de energia ECO e modo de prioridade FV.</p>
<p>4. Oferece várias interfaces de saída, com suporte a saída CA e também a saídas CC 12 V e CC 5 V, para atender a diversas necessidades de energia.</p>
<p>5. Regulador de bypass CA e carregador CA integrados garantem fornecimento estável durante quedas da alimentação CA ou comutação de carga.</p>
<p>6. A corrente de carga CA permite ajuste na faixa de 0–30 A, facilitando o dimensionamento conforme a capacidade da bateria e os requisitos de uso.</p>
<p>Os seis modelos acima são os conversores de 5000 watts mais vendidos da Xindun Power no mercado solar global. Esperamos que essas informações ajudem mais clientes a escolher o conversor de energia certo. Como fabricante profissional de conversores de energia solar, a Xindun Power oferece uma faixa de potência de 300 watts a 160 quilowatts para atender às necessidades de diferentes sistemas de energia e a vários projetos off-grid. Também oferecemos serviços de personalização OEM/ODM com base nos requisitos do ambiente elétrico local. Se você procura um conversor de energia solar que atenda às necessidades de potência do seu mercado, a Xindun Power é o seu melhor fornecedor.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/can-inverter-run-only-on-sun-panel.html",
        "title_en": "Can inverter run only on sun panel?",
        "title_pt": "O inversor pode funcionar apenas com painel solar?",
        "seo_title_pt": "O inversor pode funcionar apenas com painel solar?",
        "focuskw_pt": "inversor de painel solar",
        "description_pt": (
            "Este artigo explica que o inversor não depende apenas do painel solar para funcionar; "
            "a eletricidade armazenada na bateria também é uma fonte importante de energia, capaz de "
            "alimentar o inversor de forma contínua em dias nublados ou à noite."
        ),
        "body_html": """
<p>Muitas regiões do mundo ainda enfrentam problemas como fornecimento instável de energia, quedas frequentes de energia e custos de eletricidade em alta. As razões dessas dificuldades de fornecimento incluem interrupções na produção de energia causadas por eventos climáticos extremos frequentes, oferta insuficiente devido ao esgotamento das reservas de energia tradicional, aumento da demanda de eletricidade impulsionado pela recuperação econômica global e infraestrutura de rede envelhecida, com dificuldade para lidar com picos de carga. Esse aumento da demanda de eletricidade impulsionou o desenvolvimento dos sistemas de painéis solares, e o uso do inversor de painel solar, como componente central desses sistemas, aumentou de forma significativa, tornando-se gradualmente um dispositivo indispensável de conversão de energia na vida e no trabalho diários.</p>
<p>No entanto, muitos clientes que compram um sistema de painéis solares têm um equívoco sobre o inversor de painel solar: acreditam que ter painéis solares é suficiente para o inversor funcionar. Será que isso é verdade? A Xindun Power vai explorar essa questão em profundidade a seguir.</p>
<h2>O que é o inversor de painel solar?</h2>
<p>O inversor de painel solar é a “ponte” que liga o painel solar aos aparelhos elétricos. Sua função central é converter a energia elétrica para a forma elétrica utilizável. Essa função depende da operação coordenada de dois componentes centrais: o painel solar e o inversor.</p>
<p>Os painéis solares são os “coletores de energia” do sistema de painéis solares e operam com base no efeito fotovoltaico.</p>
<p>Sua função principal é converter diretamente a luz solar em corrente contínua (CC). Eles são compostos por células solares. Quando a luz solar incide sobre a superfície da célula, ocorre o efeito fotovoltaico, gerando corrente elétrica. A capacidade de geração do painel solar é afetada por fatores como intensidade da luz solar, ângulo de instalação, temperatura e obstruções, e a saída CC nem sempre é estável. Painéis solares feitos de materiais diferentes variam em eficiência de conversão, custo e estabilidade. Os painéis de silício monocristalino têm maior eficiência de conversão, chegando a 20%-25%, e oferecem desempenho estável, mas são mais caros. Os painéis de silício policristalino têm eficiência de conversão entre 15% e 20%, custo menor e uso mais amplo.</p>
<p>O inversor é o “conversor de energia” do sistema de painéis solares. Sua função é converter a corrente contínua (CC) gerada pelos painéis solares em corrente alternada (CA) usada pelos aparelhos do dia a dia. A maioria dos eletrodomésticos, como geladeiras, ar-condicionados e televisores, precisa de CA para funcionar, o que torna o inversor um “hub de conversão de energia” indispensável no sistema de painéis solares. O inversor de painel solar da Xindun Power não apenas converte energia elétrica, como também oferece regulação de tensão, gerenciamento de energia, funções de proteção e monitoramento do sistema.</p>
<p>Painéis solares e inversores são os componentes centrais do inversor de painel solar. Então, o inversor só pode gerar eletricidade a partir dos painéis solares?</p>
<p>A resposta é não. Embora os painéis solares sejam a principal fonte inicial de energia do sistema de painéis solares, o inversor não depende apenas deles para funcionar. Além dos painéis solares, as baterias desempenham um papel crucial no sistema. Durante o dia, quando a luz solar é abundante, parte da eletricidade gerada pelos painéis solares é fornecida diretamente às cargas pelo inversor, enquanto o excedente é armazenado na bateria. À noite, quando a luz solar insuficiente faz os painéis solares pararem de gerar, ou em caso de falha da rede, as baterias atuam como energia de backup, fornecendo CC ao inversor, que a converte em CA para garantir que as cargas continuem operando normalmente.</p>
<p>Um sistema completo de painéis solares costuma ser composto por painéis solares, inversor, bateria e controlador solar. Em todo o processo de carregamento da bateria pelos painéis solares e de alimentação do inversor pela bateria, o controlador solar é um componente central indispensável, essencialmente o “administrador” do sistema de painéis solares. Sua função principal é gerenciar com precisão o processo de carga e descarga das baterias: durante o carregamento, evita a sobrecarga, prevenindo danos por superaquecimento e perda de eletrólito e, assim, prolongando a vida útil da bateria; durante a descarga, evita a descarga excessiva, prevenindo a redução de capacidade e a degradação de desempenho.</p>
<p>Esses componentes, como partes centrais do sistema de energia solar, trabalham juntos para garantir a operação estável do sistema e o aproveitamento eficiente da energia solar.</p>
<h2>Por que o painel solar é tão importante para o inversor?</h2>
<p>A correspondência de parâmetros entre painéis solares e inversores afeta diretamente a eficiência do sistema. Parâmetros como a faixa de tensão MPPT do inversor e o limite de tensão de entrada CC devem corresponder rigorosamente à tensão de saída após a associação em série dos painéis solares. Por exemplo, a faixa comum de tensão MPPT de um inversor string é 450-1000 V. A tensão após a associação em série dos painéis solares deve ficar dentro dessa faixa para que o inversor ative com eficácia a função MPPT e rastreie o ponto de máxima potência. Se a tensão ficar abaixo do limite inferior do MPPT, o inversor pode não funcionar corretamente; se a tensão ultrapassar o limite superior da entrada CC, a proteção contra sobretensão será acionada, fazendo o inversor desligar ou até ser danificado. Ao mesmo tempo, a potência nominal do inversor também deve corresponder à potência máxima de saída do painel solar, para evitar sobrecarga e situações acima do limite que gerem desperdício de energia, ou potência de entrada insuficiente que impeça o inversor de partir.</p>
<p>A proteção coordenada do painel solar e do inversor garante a segurança do sistema. Quando o painel solar apresenta falhas como sombreamento ou trincas, pode ocorrer tensão ou corrente de saída anômala. Ao detectar essa anomalia por meio de sensores internos, o inversor reduzirá a potência de saída da string correspondente ou acionará o modo de suspensão da string para evitar que a falha se espalhe. Por outro lado, se o inversor apresentar falhas de sobretemperatura ou sobrecorrente, ele desconectará imediatamente o circuito de entrada CC do painel solar para evitar que a falha o afete. Esse mecanismo de proteção coordenada é uma garantia crucial para a operação segura de todo o sistema de painéis solares.</p>
<p>A análise acima sobre painel solar e inversor tem como objetivo ajudar os clientes a compreender corretamente o inversor de painel solar. Como fabricante de origem de inversores de painel solar, a Xindun Power oferece uma gama diversificada de inversores, incluindo inversor off-grid, inversor híbrido, inversor monofásico / de fase dividida / trifásico, inversor de alta frequência/baixa frequência e gerador solar. Também fornecemos componentes do sistema de painéis solares, como painel solar, controlador solar e bateria solar. Se você não tiver certeza de como dimensionar um sistema completo de painéis solares para o seu projeto solar, a Xindun Power oferece serviço de personalização em um só lugar.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/how-to-do-inverter-battery-size-calculation-to-choose-the-right-lithium-battery.html",
        "title_en": "How to do inverter battery size calculation to choose the right lithium battery?",
        "title_pt": "Como calcular o tamanho da bateria do inversor para escolher a bateria de lítio certa?",
        "seo_title_pt": "Como calcular o tamanho da bateria do inversor para escolher a bateria de lítio certa?",
        "focuskw_pt": "cálculo do tamanho da bateria do inversor",
        "description_pt": (
            "Este artigo analisa a importância de combinar a capacidade do inversor e da bateria de lítio, "
            "compartilha métodos rápidos de cálculo e princípios de seleção, e ajuda os usuários a escolher "
            "a bateria de lítio certa para melhorar a estabilidade do sistema e evitar sobrecorrente e falhas."
        ),
        "body_html": """
<p>Feliz Ano Novo a todos! A Xindun Power deseja a todos uma vida feliz em 2026, e continuaremos a oferecer uma fonte contínua de energia para as suas vidas maravilhosas.</p>
<p>Neste episódio, vamos discutir a relação entre inversor e bateria. Recentemente, recebemos o retorno de clientes e de nossos distribuidores: quando o inversor e a bateria de lítio trabalham juntos, o inversor fica alternando entre o modo de espera e o modo de saída com prioridade da bateria. Qual é a causa disso?</p>
<p>Discutimos esse problema com nossa equipe de engenharia, e a conclusão é que o conjunto de baterias de lítio do cliente é pequeno demais. Por exemplo, para um inversor de 5 kW, a Xindun Power recomenda uma bateria de lítio de 10 kWh ou 15 kWh. Como as baterias de lítio sofrem uma queda súbita de tensão pouco antes de se esgotarem, se a capacidade da bateria for pequena demais — por exemplo, apenas metade da potência de saída do inversor —, o inversor se comunica com a bateria de lítio e recebe o sinal de que a tensão da bateria atingiu o valor mínimo. Em seguida, ele para de alimentar a carga. Ao mesmo tempo, quando a bateria para de descarregar, sua tensão recupera de súbito o valor normal. O inversor, nessa situação, recebe outro sinal da bateria: a tensão da bateria se recuperou. Então ele volta a alimentar a carga, fazendo a tensão da bateria cair ao valor mínimo pela segunda vez. Esse ciclo se repete, fazendo o inversor alternar constantemente entre o modo de espera e o modo de saída com prioridade da bateria.</p>
<p>Recomendamos que a capacidade da bateria seja 2 a 3 vezes a potência de saída do inversor. Dessa forma, mesmo quando a tensão da bateria atinge um valor relativamente baixo, a maior capacidade da bateria permite uma potência de saída maior para o inversor, evitando o ciclo vicioso mencionado.</p>
<p>Outra vantagem de usar uma capacidade de bateria maior é que, quando a bateria está quase esgotada, mas o inversor ainda opera com carga pesada, uma bateria de lítio de pequena capacidade, com a tensão já muito baixa, aumentará a corrente de descarga para manter a potência exigida, podendo até fornecer corrente excessiva ao inversor. Nessa situação, a placa de potência do inversor tem grande probabilidade de queimar. É por isso que alguns clientes dizem: “Eu estava apenas usando o inversor normalmente, mas ele quebrou de repente.”</p>
<p>Também informamos que usar uma bateria de lítio com capacidade suficientemente grande evitará esse problema.</p>
<p>Então, qual capacidade de bateria é necessária para que o sistema seja utilizável? Vamos ensinar um truque simples de cálculo do tamanho da bateria do inversor: o tempo de backup da bateria à noite é de aproximadamente 6 a 8 horas. Com base nessa regra, sugerimos que a capacidade da bateria seja 1 a 2 vezes a potência de saída do inversor.</p>
<p>Por exemplo, um inversor de 1 kW 12 V pode considerar uma bateria de lítio de 12,8 V 100 Ah ou 200 Ah. Um inversor de 3 kW 24 V pode usar uma bateria de 25,6 V 200 Ah, e um inversor de 10 kW 48 V pode usar uma bateria de lítio de 51,2 V 300 Ah ou 400 Ah.</p>
<p>É claro que o mais importante é decidir o tamanho da bateria de acordo com o seu orçamento, pois as baterias não são baratas.</p>
<p>Se você tiver alguma dúvida, fique à vontade para entrar em contato conosco; estamos sempre online.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/what-is-split-phase-parallel-hybrid-inverter.html",
        "title_en": "What Is Split Phase Parallel Hybrid Inverter?",
        "title_pt": "O que é o inversor híbrido paralelo de fase dividida?",
        "seo_title_pt": "O que é o inversor híbrido paralelo de fase dividida?",
        "focuskw_pt": "inversor híbrido paralelo de fase dividida",
        "description_pt": (
            "O inversor híbrido Xindun pode operar sem bateria quando funciona como unidade independente "
            "e, ao mesmo tempo, oferecer saídas de tensão monofásica, de fase dividida e trifásica para "
            "atender aos requisitos de tensão dupla do mercado sul-americano."
        ),
        "body_html": """
<p>Olá a todos. Em nosso artigo anterior, “Por que o melhor inversor solar de fase dividida importa para o sistema solar?”, apresentamos as funções de carga/descarga e de conexão em paralelo do inversor da série HU. A Xindun Power continuará apresentando mais duas funções do inversor híbrido paralelo da série HU:</p>
<p>Quando um único inversor híbrido paralelo da série HU está em operação, os usuários podem optar por operá-lo sem bateria.</p>
<p>A natureza concedeu à América do Sul um presente único: sol abundante e clima agradável. Essas também são condições para aproveitar plenamente a energia solar.</p>
<p>Em dias ensolarados, os usuários podem optar por fazer o inversor híbrido paralelo da série HU alimentar diretamente a carga com a energia solar gerada pelos painéis solares, sem necessidade de bateria. O inversor híbrido paralelo da série HU pode alimentar 100%-110% de sua potência de saída a partir dos painéis solares, o que pode atender às necessidades de eletricidade de uma residência ou escritório típicos durante o dia.</p>
<p>Três opções de tensão de saída: monofásica 110 V CA / fase dividida 220 V CA / trifásica 220 V CA no padrão sul-americano.</p>
<p>Quando vários inversores híbridos da série HU estão em paralelo, os usuários podem obter três opções de tensão de saída: saída monofásica 110 V, saída de fase dividida 220 V e saída trifásica 220 V em conformidade com o padrão da rede sul-americana, atendendo aos requisitos de tensão de diferentes dispositivos elétricos. Essa configuração flexível torna o sistema de inversor híbrido HU amplamente aplicável a cenários residenciais, comerciais e de pequena indústria, com vantagens particularmente significativas em áreas com redes instáveis ou falta de infraestrutura.</p>
<p>Lembre-se de acompanhar o nosso próximo artigo.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/why-solar-inverter-and-battery-for-home-is-the-smart-choice-for-stable-electricity.html",
        "title_en": "Why Solar Inverter and Battery for Home Is the Smart Choice for Stable Electricity？",
        "title_pt": "Por que o inversor solar e a bateria para casa são a escolha inteligente para eletricidade estável?",
        "seo_title_pt": "Por que o inversor solar e a bateria para casa são a escolha inteligente para eletricidade estável?",
        "focuskw_pt": "inversor solar e bateria para casa",
        "description_pt": (
            "Em ambientes com redes instáveis e quedas frequentes de energia, o inversor solar e a bateria "
            "para casa fornecem energia estável e contínua às cargas residenciais 24 horas por dia, por meio "
            "da geração solar e do armazenamento de energia na bateria."
        ),
        "body_html": """
<p>Nos últimos anos, muitas casas foram obrigadas a buscar a geração solar devido a fatores como infraestrutura de rede envelhecida, atraso no desenvolvimento energético regional, fonte única de energia e ambientes adversos. Flutuações frequentes de tensão causam partidas e paradas repetidas das cargas domésticas, acelerando o envelhecimento de aparelhos como ar-condicionados e geladeiras, levando a falhas frequentes e vida útil reduzida. Em algumas áreas, o racionamento e o fornecimento rotativo de energia tornaram-se a norma nos picos de verão e nas temporadas de aquecimento de inverno, interrompendo a rotina diária. Cada vez mais usuários percebem a importância de um fornecimento estável de energia.</p>
<p>Com a maturidade e a ampla adoção da tecnologia de geração solar, muitas casas optam por instalar um sistema solar no telhado, na esperança de reduzir a dependência da rede por meio da autogeração. Durante o dia, a luz solar abundante pode fornecer uma quantidade considerável de eletricidade para a casa, reduzindo os custos de eletricidade em certa medida. No entanto, depender apenas dos painéis solares não resolve por completo o problema da estabilidade da energia. A geração solar depende significativamente do horário e do clima; quando a noite chega, em tempo nublado ou chuvoso, ou quando a rede desliga de súbito, as casas ainda podem enfrentar o risco de falta de energia. Por isso, o inversor solar e a bateria para casa estão se tornando uma tendência na geração contínua de energia residencial. A seguir, analisaremos em profundidade por que o inversor solar e a bateria para casa são a escolha inteligente para um fornecimento estável de energia residencial.</p>
<h2>O inversor solar e a bateria são componentes-chave do sistema solar residencial.</h2>
<p>Um sistema solar residencial completo costuma exigir painéis solares, inversor solar, bateria e controlador solar. O inversor solar e a bateria são os componentes centrais. O inversor solar atua como o “conversor de energia” e o “hub inteligente” do sistema, convertendo a corrente contínua (CC) gerada pelos painéis solares em corrente alternada (CA) utilizável pelos eletrodomésticos. A bateria atua como um “reservatório de energia”, armazenando o excedente gerado pelo sistema solar nos períodos de luz solar abundante e evitando o desperdício de energia. Durante a noite com luz solar insuficiente, em dias chuvosos ou em quedas súbitas de energia, a bateria pode liberar imediatamente a energia armazenada, que então é convertida pelo inversor para alimentar as cargas da casa, garantindo fornecimento contínuo. Por meio do trabalho colaborativo do inversor solar e da bateria, a casa alcança fornecimento independente de energia.</p>
<h2>Por que a energia solar sozinha não resolve de verdade o problema da falta de energia residencial?</h2>
<p>Muitas pessoas podem se perguntar: se os painéis solares podem gerar eletricidade por conta própria, por que é necessário combiná-los com inversor solar e bateria, em vez de usar a energia solar diretamente? A energia solar em si é intermitente e instável, e a energia solar sozinha não resolve esse problema. A eficiência de geração dos painéis solares depende inteiramente das condições de luz solar; a geração é alta durante o dia, quando a luz é forte, e para por completo à noite. Esse ritmo de geração está desalinhado com a demanda residencial de eletricidade. Por exemplo, o pico de consumo residencial à noite é justamente o período de menor geração solar. Sem o inversor solar, a energia CC gerada pelos painéis solares não pode ser usada diretamente pelos eletrodomésticos; e se o inversor solar não estiver equipado com bateria, o sistema solar só poderá alimentar a casa quando houver luz solar suficiente. Assim que a luz solar enfraquece ou desaparece, é preciso depender da rede, sem conseguir romper a dependência da rede pública e sem conseguir lidar com quedas súbitas de energia. Mais importante ainda, um sistema solar simples não consegue garantir tensão de saída estável quando a tensão da rede flutua, o que pode danificar eletrodomésticos delicados. A combinação de inversores solares e bateria pode suavizar as flutuações da geração solar e garantir tensão de saída estável por meio da regulação de armazenamento e liberação de energia da bateria. Ao mesmo tempo, em caso de falha da rede, o sistema pode passar rapidamente ao modo off-grid, com a bateria fornecendo energia contínua, superando assim as desvantagens de depender apenas da energia solar. É claro que o inversor híbrido da Xindun Power também pode ser usado sem bateria, sendo adequado a usuários com orçamento inicial menor. Os clientes podem escolher se usam a bateria com base no consumo real de eletricidade.</p>
<h2>Por que o inversor solar e a bateria para casa são a escolha inteligente para alimentar as cargas residenciais?</h2>
<p>A combinação de inversor solar e bateria maximiza o uso dos recursos de energia solar, reduzindo a dependência da casa em relação à energia da rede e, assim, diminuindo a conta de luz. Ao mesmo tempo, com a maturidade da tecnologia de armazenamento de energia e a queda contínua do custo das baterias, o prazo de retorno de um sistema residencial de inversor solar e bateria encurtou para 6 a 8 anos, tornando-o altamente viável economicamente para as casas. Nosso sistema de inversor solar e bateria conta com funções abrangentes de proteção, incluindo proteção contra sobrecarga, proteção contra descarga excessiva e proteção contra curto-circuito, prevenindo de forma eficaz riscos de segurança causados por falhas de circuito. Também possui capacidade de comunicação BMS com bateria de lítio, monitorando em tempo real a geração, o consumo e o estado de armazenamento da bateria, com programação inteligente para garantir operação segura e estável do sistema e prolongar de forma eficaz a vida útil da bateria. Em clima extremo ou falhas da rede, o sistema de inversor solar e bateria pode servir como fonte de energia de emergência, garantindo a operação contínua de cargas críticas como geladeiras e equipamentos médicos, acrescentando uma camada importante de proteção à segurança da casa.</p>
<h2>Por que escolher o inversor solar e a bateria da Xindun Power para a sua casa?</h2>
<p>A Xindun Power é uma fabricante profissional de inversores solares, baterias e outros módulos solares há 21 anos. Temos uma equipe interna de P&amp;D com mais de 30 profissionais de elite, desenvolvendo inversores solares adequados a vários ambientes residenciais para mais de 200.000 famílias em todo o mundo. Nossos sistemas solares são compatíveis com vários tipos de bateria, como bateria de lítio, bateria de chumbo-ácido e bateria de gel. Os clientes podem escolher a bateria adequada com base no orçamento e nas necessidades reais de eletricidade. Nosso sistema de inversor solar e bateria fornece saída estável 24 horas para as cargas da casa, sendo amplamente usado em áreas com flutuações frequentes da rede, escassez de energia e altos custos de eletricidade, com numerosos casos de aplicação bem-sucedidos. Seja para uso residencial ou comercial, oferecemos atendimento individualizado e suporte técnico.</p>
<p>A seguir estão algumas aplicações do inversor solar e da bateria Xindun para casa:</p>
<p>{img1}</p>
<p>Se você quiser saber mais informações sobre “inversor solar e bateria para casa”, conforme listado abaixo, fique à vontade para entrar em contato com a Xindun Power.</p>
<p>De que tamanho de inversor solar e bateria eu preciso para a minha casa?</p>
<p>O inversor solar e a bateria podem alimentar a casa inteira?</p>
<p>Por quanto tempo a bateria pode fornecer energia durante um apagão?</p>
<p>Esse sistema é adequado para áreas off-grid ou com rede instável?</p>
<p>O inversor pode funcionar com baterias de lítio como LiFePO4?</p>
<p>Posso ampliar a capacidade da bateria no futuro?</p>
<p>O sistema oferece operação híbrida solar + rede + bateria?</p>
<p>Quais eletrodomésticos podem ser alimentados ao mesmo tempo?</p>
<p>A instalação é complicada e vocês fornecem diagramas de fiação?</p>
<p>Qual é a vida útil e a garantia do inversor e da bateria?</p>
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
