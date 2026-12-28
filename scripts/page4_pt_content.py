#!/usr/bin/env python3
"""Portuguese reader-facing copy for xindun-power news page 4.

Listing: https://www.xindun-power.com/news/4.html
The WordPress title is already the page H1; do not prepend an 18pt title in the body.
Featured images stay out of the body. Extra images use {img1}, {img2}, ...
"""

from __future__ import annotations

import re

ARTICLES = [
    {
        "source_url": "https://www.xindun-power.com/industry-news/what-is-all-in-one-hybrid-solar-inverter.html",
        "title_en": "What is All In One Hybrid Solar Inverter?",
        "title_pt": "O que é o inversor solar híbrido tudo-em-um?",
        "seo_title_pt": "O que é o inversor solar híbrido tudo-em-um?",
        "focuskw_pt": "inversor solar híbrido tudo-em-um",
        "description_pt": (
            "O inversor solar híbrido tudo-em-um integra o inversor, o controlador de carga solar e a bateria "
            "num único equipamento, oferecendo funcionalidade plug and play e fornecendo energia estável à carga."
        ),
        "body_html": """
<p>Ao montar um sistema solar, os clientes costumam comprar o inversor solar, o controlador de carga solar e os módulos de bateria de armazenamento de energia em separado para depois os montar. Muitos utilizadores consideram o processo de instalação complexo e a cablagem trabalhosa, o que é, sem dúvida, um desafio para muitas famílias e empresas. Com o avanço da tecnologia, o inversor solar híbrido tudo-em-um está a tornar-se gradualmente a tendência principal do mercado. Então, porque é que esta solução tudo-em-um é tão popular? Que comodidades e vantagens traz?</p>
<h2>O que é o inversor solar híbrido tudo-em-um?</h2>
<p>O inversor solar híbrido tudo-em-um, também chamado gerador solar tudo-em-um, é um equipamento de geração de energia com desenho integrado. Combina o inversor solar, o controlador de carga solar e a bateria numa única unidade. A corrente contínua (CC) gerada pelos painéis solares entra primeiro no sistema, onde o controlador de carga solar integrado a regula e gere de forma eficiente, garantindo o máximo aproveitamento da energia solar em diferentes condições de luminosidade. Quando é necessária eletricidade, o inversor solar converte de forma estável a CC em CA para alimentar cargas residenciais ou comerciais. Se a eletricidade gerada ultrapassar a procura imediata, o excedente é automaticamente armazenado na bateria, reservando energia para cenários especiais como a noite sem sol, dias nublados ou chuvosos, ou cortes súbitos de energia, assegurando um fornecimento contínuo.</p>
<p>Em comparação com o sistema solar tradicional, o inversor híbrido integrado também oferece a vantagem de um “controlo colaborativo mais preciso”. O inversor solar híbrido tudo-em-um da Xindun Power não é uma simples integração: alcança uma colaboração profunda através de um sistema de controlo inteligente que monitoriza em tempo real dados-chave como a intensidade da luz solar, o nível da bateria e a potência da carga, ajustando em conformidade as estratégias de carregamento e de alimentação. Por exemplo, quando a bateria está prestes a ficar totalmente carregada, o controlador ajusta automaticamente a corrente de carga para evitar sobrecarga e danos na bateria; quando a potência da carga muda de súbito, o inversor responde rapidamente para manter estáveis a tensão e a frequência de saída, evitando que flutuações de tensão danifiquem equipamentos de precisão. A geração em tempo real, a energia restante da bateria e o estado de funcionamento da carga também podem ser consultados remotamente através de uma aplicação móvel, para uma gestão inteligente remota unificada.</p>
<h2>Porque é que cada vez mais clientes escolhem o inversor solar híbrido tudo-em-um?</h2>
<p>As instalações solares tradicionais exigem um investimento significativo de tempo na escolha de um inversor solar, de um controlador de carga solar e de uma bateria de armazenamento compatíveis, seguindo-se a contratação de técnicos profissionais para ligar a cablagem e ajustar os parâmetros. Este processo demora muitas vezes 1 a 2 dias ou até mais, resultando em custos de mão de obra elevados. Em contraste, o inversor solar híbrido tudo-em-um adota um desenho integrado e plug and play, reunindo o inversor solar, o controlador de carga solar e a bateria numa única unidade. Daí resulta uma estrutura mais compacta, cablagem clara e menor ocupação de espaço, permitindo instalação no chão. Uma ligação correta entre os painéis solares e o inversor solar híbrido permite que o equipamento arranque e alimente a carga sem instalação complexa. Os nossos inversores solares híbridos tudo-em-um são enviados pré-montados, eliminando problemas potenciais como mau contacto e erros de cablagem que podem ocorrer na ligação manual. Isto encurta o ciclo de instalação, melhora a estabilidade do sistema e torna a montagem do sistema solar simples e eficiente.</p>
<h2>Onde é adequado o inversor solar híbrido tudo-em-um?</h2>
<p>Com o seu desenho tudo-em-um e estrutura simples, o inversor solar híbrido tudo-em-um é adequado a casas, escritórios, supermercados, campismo ao ar livre e outros cenários. Para casas com redes elétricas instáveis e necessidade de instalação conveniente e alimentação independente, o tamanho compacto dispensa cablagem complexa: basta ligar a porta de carregamento para alimentar as cargas domésticas e garantir rapidamente o funcionamento contínuo das cargas críticas durante cortes de energia. Em zonas rurais e remotas com cobertura incompleta da rede, onde muitas vezes faltam equipas profissionais de instalação fotovoltaica, o desenho integrado do nosso inversor híbrido evita problemas de compatibilidade entre componentes, dispensa instalação complexa e oferece operação simples e conveniente. Para cenários móveis sem cobertura da rede, como campismo, viagens em autocaravana e trabalho de campo, o desenho integrado proporciona portabilidade; a unidade pequena pode ser facilmente transportada num veículo ou com o equipamento. Combinado com painéis solares, permite um processo plug and play de “carregamento solar, armazenamento de energia e alimentação”, resolvendo por completo o problema da falta de eletricidade no exterior sem necessidade de instalação e comissionamento complexos no local.</p>
<h2>Porque escolher o inversor solar híbrido tudo-em-um da Xindun Power?</h2>
<p>A Xindun Power é uma fabricante profissional de inversores solares híbridos tudo-em-um. Estamos empenhados na inovação, fornecendo aos clientes soluções solares integradas com estrutura mais simples, utilização mais fácil e funcionamento mais estável. A nossa gama de inversores solares híbridos tudo-em-um vai de 300 W a 10 kW, cobrindo necessidades diversas desde energia residencial e pequenas cargas comerciais até projetos exteriores e off-grid. Além disso, os inversores solares híbridos tudo-em-um passam por montagem interna, correspondência do sistema e testes funcionais antes de saírem da fábrica, garantindo que o equipamento está pronto a usar quando chega ao cliente e evitando erros de cablagem, problemas de compatibilidade e riscos de segurança que podem surgir da montagem própria. Seguem-se dois inversores solares híbridos tudo-em-um Xindun recomendados:</p>
<h2>Inversor solar híbrido tudo-em-um da série ESS 500W-7000W</h2>
<p>Tensão da bateria: CC 12 V/24 V/48 V</p>
<p>Tensão de saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Oferece várias interfaces de saída, incluindo CA, CC 12 V e CC 5 V, para satisfazer diferentes requisitos de carga.</p>
<p>2. Desenho integrado, com elevada integração do inversor, do controlador solar PWM/MPPT e do sistema de bateria de chumbo-ácido.</p>
<p>3. Potência de pico até 3 vezes a potência nominal, satisfazendo os requisitos de arranque com corrente elevada.</p>
<p>4. Visualização em tempo real dos códigos de falha para um acompanhamento claro do estado de funcionamento.</p>
<p>5. Corrente de carga CA ajustável de 0–30 A.</p>
<p>6. Suporta várias estratégias de funcionamento, incluindo prioridade CA, modo de poupança de energia e prioridade solar.</p>
<p>7. Regulador de tensão AVR integrado para uma saída de onda senoidal pura mais estável.</p>
<p>Esta secção contém informação estrutural sobre o inversor solar híbrido tudo-em-um da série ESS:</p>
<p>{img1}</p>
<p>{img2}</p>
<h2>Inversor solar híbrido tudo-em-um da série ESS-Li 300W-10KW</h2>
<p>Tensão da bateria: CC 12,8 V/25,6 V/51,2 V</p>
<p>Tensão de saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Desenho tudo-em-um, combinando controlador de carga solar MPPT, inversor e bateria de lítio para uma instalação rápida e fácil.</p>
<p>2. Suporta monitorização inteligente WiFi/APP, permitindo acompanhar o estado do sistema a qualquer momento.</p>
<p>3. Estrutura compacta e aspeto simples, com várias interfaces de saída, incluindo USB 5 V, CC 12 V e CA.</p>
<p>4. Múltiplos mecanismos de proteção de segurança, com comunicação BMS da bateria para um funcionamento mais seguro do sistema.</p>
<p>5. Suporta carregamento por energia solar, rede CA e geradores a gasóleo/gasolina, oferecendo maior flexibilidade no acesso à energia.</p>
<p>Esta secção contém informação estrutural sobre o inversor solar híbrido tudo-em-um da série ESS-Li:</p>
<p>{img3}</p>
<p>{img4}</p>
<p>{img5}</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/industry-news/can-parallel-hybrid-inverter-use-batteryless-operation-mode.html",
        "title_en": "Can Parallel Hybrid Inverter Use Batteryless Operation Mode?",
        "title_pt": "O inversor híbrido paralelo pode usar o modo de operação sem bateria?",
        "seo_title_pt": "O inversor híbrido paralelo pode usar o modo de operação sem bateria?",
        "focuskw_pt": "inversor híbrido paralelo",
        "description_pt": (
            "Um inversor híbrido independente pode suportar o modo sem bateria, funcionando apenas com energia FV ou da rede; "
            "no entanto, o sistema em paralelo deve estar ligado à bateria e não suporta operação sem bateria."
        ),
        "body_html": """
<p>Artigos anteriores apresentaram como usar o inversor híbrido paralelo em vários modos de funcionamento, incluindo o modo de operação sem bateria. No entanto, muitos utilizadores ainda perguntam o que é o modo de operação sem bateria. A seguir, a Xindun explica em detalhe o que é o modo de operação sem bateria.</p>
<p>O modo de operação sem bateria refere-se ao estado em que o inversor híbrido paralelo ainda consegue fornecer energia apenas através da energia solar ou da rede, sem ligar qualquer bateria. Este modo pode ser usado quando os utilizadores só querem que o inversor gere energia solar para autoconsumo ou forneça de forma estável a energia da rede, sem ativar temporariamente o backup de armazenamento. Além disso, a função de operação sem bateria dos inversores híbridos paralelos reduz o limiar de investimento inicial e aumenta a flexibilidade de utilização do sistema solar.</p>
<p>O inversor híbrido paralelo em modo de operação sem bateria é usado habitualmente em dois cenários:</p>
<p>1. Os utilizadores querem instalar primeiro o sistema solar e, mais tarde, acrescentar baterias de armazenamento conforme a necessidade.</p>
<p>2. Os utilizadores só precisam de energia solar para autoconsumo e não necessitam de uma fonte de energia de backup.</p>
<p>Quando o inversor híbrido paralelo não está ligado à bateria, precisa de estar ligado à rede ou à energia solar para arrancar:</p>
<p>1. Arranque pela rede: ligue a uma rede normal (tensão CA dentro do intervalo permitido) e o inversor estabelecerá a sua alimentação interna e arrancará.</p>
<p>2. Arranque pela energia solar: ligue o campo solar. Quando houver luz solar suficiente (tensão solar dentro do intervalo MPPT), o inversor usa a energia solar para estabelecer a alimentação interna e arrancar.</p>
<p>Quando o inversor híbrido paralelo está em modo de operação sem bateria, algumas funções ficam limitadas ou indisponíveis:</p>
<p>1. Proteção contra sobrecarga: sem bateria, o inversor não consegue fornecer apoio instantâneo de potência. Se a carga incluir equipamentos indutivos como motores e bombas, a corrente de arranque pode ser 3 a 5 vezes o valor nominal. Garanta que a potência nominal do inversor é suficiente; caso contrário, a proteção contra sobrecarga pode ser acionada.</p>
<p>2. Função de energia de backup: quando a rede falha ou o sistema solar é insuficiente/indisponível (dias nublados/noite), o sistema deixa completamente de fornecer energia e não consegue alimentar a carga.</p>
<p>3. Armazenamento de energia e corte de picos: não consegue armazenar energia elétrica, pelo que não pode aplicar a estratégia económica de carregar a bateria nas horas de vazio e descarregá-la nas horas de ponta.</p>
<p>4. Melhoria da qualidade da energia: não consegue fornecer, através da saída do inversor com bateria, uma alimentação em onda senoidal pura mais estável do que a da rede (no modo bypass, a carga usa diretamente a energia da rede).</p>
<p>5. Algumas definições avançadas: os parâmetros relacionados com o carregamento e a descarga da bateria no menu (como corrente de carga, tensão de carga de absorção/flutuação, etc.) ficam inválidos ou inaplicáveis.</p>
<h2>Que inversores híbridos Xindun suportam o modo de operação sem bateria?</h2>
<p>Todos os inversores híbridos de alta frequência da Xindun suportam o modo de operação sem bateria. Os inversores das séries Xindun HFP, HFP-C, HFP-E, HFP-S, HU e HP Plus+ são todos inversores híbridos paralelos que podem ser configurados nos modos híbrido/off-grid/on-grid, com funções cooperativas e complementares de solar/rede/bateria, e todos suportam o modo de operação sem bateria.</p>
<div style="overflow: auto;"><table border="1" cellspacing="0" style="width: 750px;">
<tbody>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img1}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido sem bateria da série HFP 1KW-12.3KW</p>
<p>CC 12 V/24 V/48 V para CA 220/230/240 V</p>
<p>Suporta fluxo bidirecional de energia, permitindo que tanto a energia solar como a da rede carreguem a bateria, tornando o uso da energia mais flexível. Controlador solar MPPT integrado com tensão máxima de entrada solar de 500 V, permitindo um aproveitamento eficiente da geração solar.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img2}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido sem bateria da série HFP-C 4.3KW-12.3KW</p>
<p>CC 24 V/48 V para CA 220/230/240 V</p>
<p>Apresenta um desenho elegante com faixa de luz RGB em anel, com oito cores ajustáveis. Também dispõe de duas saídas CA.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img3}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido sem bateria da série HFP-S 3.3KW-12.3KW</p>
<p>CC 24 V/48 V para CA 220/230/240 V</p>
<p>O desenho de dupla saída CA oferece saídas com a mesma frequência, tensão e fase, divididas em saída principal e saída secundária, permitindo uma gestão inteligente da carga.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img4}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido sem bateria da série HFP-E 3.3KW-12.3KW</p>
<p>CC 24 V/48 V para CA 220/230/240 V</p>
<p>Com painel LCD remoto destacável, permite uma montagem fácil de usar e um desenho flexível. Também suporta duas saídas CA.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img5}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido paralelo da série HU 10KW/12KW (EUA)</p>
<p>CC 48 V para CA 100/105/110/120 V, L1-N-L2 (L1-L2: 200/210/220/240 Vca; L1-N/L2-N: 100/105/110/120 Vca)</p>
<p>Suporta a configuração de entrada e saída de fase dividida ou de entrada e saída monofásica no padrão americano, sendo adequado ao mercado latino-americano. Também suporta operação em paralelo para responder a necessidades flexíveis de expansão.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img6}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido paralelo da série HP PLUS+ 10KW/12KW (UE)</p>
<p>CC 48 V para CA 200 V/208 V/220 V/230 V/240 V</p>
<p>Suporta operação em paralelo, com até 6 unidades ligadas em paralelo para responder à procura de potência em diferentes momentos. Também dispõe de definições de carga e descarga por horário de utilização, para aproveitar as tarifas de ponta e de vazio e poupar nos custos de eletricidade.</p>
</td>
</tr>
</tbody>
</table></div>
<p>O modo de operação sem bateria dos inversores híbridos oferece maior flexibilidade aos utilizadores, permitindo iniciar projetos solares com menor custo. Os utilizadores precisam de compreender claramente que a função central é a geração e o uso sob procura, e não o armazenamento de energia ou a energia de backup. Ao instalar um sistema solar, os utilizadores devem decidir se configuram a bateria na fase inicial da instalação, com base nas necessidades reais de energia de backup e de gestão tarifária ponta-vazio.</p>
<h2>O sistema paralelo de inversores híbridos Xindun pode funcionar em modo sem bateria?</h2>
<p>A função de operação em paralelo do inversor híbrido paralelo permite expandir de forma flexível a potência do sistema para responder a procuras elétricas de maior escala, sendo a solução preferida para projetos solares industriais, comerciais e residenciais de grande dimensão. O nosso inversor suporta a função de operação em paralelo e também a operação sem bateria em modo independente, como os inversores híbridos Xindun HP Plus+ e HU. Ao ligar inversores em paralelo, muitos utilizadores preocupam-se com uma questão: o sistema paralelo de inversores híbridos paralelos suporta operação sem bateria?</p>
<h2>O modo de operação sem bateria do inversor híbrido paralelo pode ser usado no sistema em paralelo?</h2>
<p>A resposta é não. Na configuração do sistema paralelo de inversores, todos os inversores em paralelo devem estar ligados ao mesmo banco de baterias. Os sistemas em paralelo não suportam operação sem bateria. Isto é fundamental para garantir o arranque normal, o funcionamento sincronizado e a estabilidade a longo prazo do sistema paralelo.</p>
<p>O banco de baterias fornece uma referência estável e unificada de tensão do barramento CC para todos os inversores em paralelo. Esta é a base física para alcançar uma distribuição precisa de potência, a partilha de corrente e a sincronização de fase de saída entre vários equipamentos. Vários inversores precisam de fazer a distribuição de potência e a sincronização de saída com base nesta referência. Sem bateria, o uso direto da energia solar pode levar à instabilidade do sistema devido à distribuição desigual da potência solar. Isto pode causar falha da operação em paralelo do inversor híbrido, saída anómala ou entrada direta no modo de proteção contra falhas.</p>
<p>Tomando o inversor híbrido Xindun como exemplo, tentar construir um sistema paralelo sem bateria não só impede o funcionamento normal como introduz vários riscos:</p>
<p><strong>1. Falha no arranque do sistema:</strong> sem a tensão inicial estável fornecida pela bateria, o inversor não consegue estabelecer o barramento normal de funcionamento, acionando diretamente alarmes como “Bateria não ligada” (código de falha 03). O sistema interpreta isto como um erro de configuração de hardware, proibindo o arranque ou parando o funcionamento para evitar danos potenciais no próprio equipamento ou nas cargas a jusante.</p>
<p><strong>2. Acionamento de várias proteções:</strong> mesmo com arranque forçado, a falta de amortecimento da tensão da bateria pode causar tensão anómala no barramento, acionando proteções de sobretensão e subtensão. Paragens frequentes não só afetam a usabilidade como podem danificar componentes centrais do inversor.</p>
<p><strong>3. Riscos de segurança:</strong> os sistemas paralelos sem bateria não têm capacidade de amortecimento para lidar com mudanças súbitas de carga e flutuações da rede, ficando muito suscetíveis a picos de corrente, o que pode levar a sobreaquecimento da cablagem, queima de componentes e outros acidentes de segurança.</p>
<h2>O papel central da bateria no sistema paralelo de inversores</h2>
<p>A bateria não é um mero “acessório” no sistema paralelo de inversores, mas um componente crucial para garantir o funcionamento estável do sistema solar; o seu papel é indispensável. Os inversores híbridos Xindun foram concebidos para integrar profundamente a gestão de três fontes de energia: solar, bateria e rede. A bateria de armazenamento desempenha um papel central em todo o sistema, atuando como tampão de energia, corte de picos e energia de backup de emergência, um papel particularmente importante nos sistemas em paralelo.</p>
<p>No sistema paralelo de inversores, o funcionamento coordenado de vários inversores depende de uma tensão de barramento estável. A bateria pode compensar rapidamente as flutuações de tensão, evitando proteções ou falhas do sistema provocadas por desequilíbrios de tensão e estabilizando a tensão do sistema.</p>
<p>Quando a carga muda de súbito (como no arranque de equipamentos de alta potência), as baterias podem libertar energia de imediato para complementar a alimentação, evitando interrupções ou paragens da saída do sistema por falta de potência e atuando como tampão de carga.</p>
<p>Quando o fornecimento solar é instável ou a rede flutua, a bateria pode armazenar o excedente e libertá-lo quando necessário, garantindo a continuidade da alimentação no sistema paralelo, desempenhando sobretudo um papel crítico de transição ao mudar de modo de funcionamento (híbrido/off-grid/on-grid).</p>
<p>Para garantir o funcionamento estável do sistema paralelo de inversores, o banco de baterias deve ser configurado estritamente de acordo com as especificações do produto, evitando a operação não autorizada em modo sem bateria. Além de garantir que a bateria está ligada, devem observar-se os seguintes pontos:</p>
<p>1. O tipo de bateria deve corresponder às definições do inversor (suporta bateria de chumbo-ácido, bateria de lítio, etc.; o tipo correspondente deve ser selecionado nos parâmetros).</p>
<p>2. A cablagem da bateria de todos os inversores em paralelo deve ser concluída em simultâneo; não é permitido ligar a bateria só a parte das unidades e deixar outras desligadas.</p>
<p>3. As baterias devem ter boa consistência (capacidade, tensão e resistência interna consistentes) para evitar afetar o sistema global devido a diferenças de desempenho de uma bateria individual.</p>
<p>4. Antes de ligar a bateria, desligue a rede, a entrada solar e os interruptores de carga de todos os inversores, para garantir um processo de cablagem seguro sem risco de choque elétrico.</p>
<p>Os nossos inversores híbridos das séries HU e HP PLUS+ — a potência de uma unidade é 10 kW/12 kW — suportam ambos a operação em paralelo, com um máximo de seis unidades em paralelo para expansão flexível e uma potência total até 60 kW/72 kW. Dispõem de modos off-grid, on-grid e híbrido, que os utilizadores podem personalizar. O controlador solar MPPT integrado permite uma tensão máxima de entrada FV até 500 Vcc, melhorando de forma eficaz a capacidade de acesso FV e a eficiência global do sistema. Incluem também definições de carga/descarga por horário de utilização, permitindo configurar estratégias de carga/descarga com base na procura real e nos hábitos de consumo, aproveitando plenamente a energia solar para cortar picos e preencher vazios, e reduzindo os custos de eletricidade.</p>
<p><strong>Então, quais são as diferenças entre eles?</strong></p>
<p>1. O HU suporta entrada e saída de fase dividida ou entrada monofásica no padrão EUA e saída de fase dividida, adaptando-se com flexibilidade a aplicações em regiões com padrão de dupla tensão dos EUA e sendo adequado a cenários residenciais e comerciais que exigem alimentação em fase dividida. Além disso, suporta quatro modos de saída em paralelo: saída monofásica em paralelo, saída de fase dividida de 2 fases em paralelo, saída de fase dividida em paralelo e saída trifásica em paralelo.</p>
<p>2. O HP Plus+ está em conformidade com a norma europeia e suporta saída monofásica ou trifásica em paralelo, cumprindo tipicamente o padrão de tensão 220 V, 50 Hz, sendo adequado a mercados como Espanha, Polónia, Portugal, Itália e Países Baixos.</p>
<p>Para mais informações sobre a operação em paralelo do inversor híbrido, contacte a equipa da Xindun Power.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/industry-news/introduction-to-parallel-hybrid-inverter-fault-codes-and-protection-functions.html",
        "title_en": "Introduction to Parallel Hybrid Inverter Fault Codes and Protection Functions",
        "title_pt": "Introdução aos códigos de falha e funções de proteção do inversor híbrido paralelo",
        "seo_title_pt": "Introdução aos códigos de falha e funções de proteção do inversor híbrido paralelo",
        "focuskw_pt": "inversor híbrido paralelo",
        "description_pt": (
            "Este artigo apresenta os códigos de falha e as funções de proteção do inversor híbrido paralelo Xindun. "
            "Ajuda os utilizadores a melhorar a segurança do sistema, a eficiência da manutenção e a fiabilidade do inversor."
        ),
        "body_html": """
<p>Os inversores solares acabam inevitavelmente por apresentar avarias ao longo do tempo no funcionamento diário. Quando ocorre uma avaria, surgem alarmes com códigos de falha. O manual de instruções indica o significado e a explicação correspondentes a cada código de falha, ajudando os utilizadores a identificar rapidamente a causa raiz do problema e a mitigar eficazmente o seu impacto. Uma compreensão aprofundada dos códigos de falha do inversor não só ajuda a garantir o funcionamento seguro e estável do equipamento, como também melhora significativamente a eficiência da manutenção.</p>
<p>Tomando o inversor híbrido paralelo Xindun como exemplo, a Xindun explica agora em detalhe o significado dos vários códigos de falha e os métodos básicos de resolução de problemas do inversor híbrido paralelo.</p>
<h2>Códigos de falha do lado da bateria: garantir a estabilidade do núcleo de armazenamento de energia</h2>
<p>Como núcleo de armazenamento de energia do inversor, o estado de funcionamento da bateria afeta diretamente o desempenho global do equipamento. Os códigos de falha relacionados estão sobretudo ligados à tensão, à corrente e ao estado da ligação.</p>
<p><strong>Código de falha "01" – BatVoltLow, alarme de subtensão da bateria</strong></p>
<p>Trata-se de uma falha de alta frequência, acionada quando a tensão da bateria desce abaixo do ponto de alarme de subtensão definido, afetando diretamente a saída. Costuma ser causada por a bateria não ter sido carregada a tempo ou por uma diminuição da autonomia. Deve verificar-se primeiro o circuito de carga da bateria para garantir que o carregamento fotovoltaico ou pela rede está normal.</p>
<p><strong>Código de falha "02" – BatOverCurrSw, proteção por software contra sobrecorrente da corrente média de descarga da bateria</strong></p>
<p>Quando a corrente de descarga da bateria ultrapassa o limiar definido por software, a proteção é ativada para evitar danos por sobrecarga da bateria, e a saída é suspensa. É necessário verificar se a carga é demasiado grande ou se existe condução anómala no circuito da bateria.</p>
<p><strong>Código de falha "03" - BatOpen, alarme de bateria não ligada</strong></p>
<p>Indica que a bateria não está ligada de forma fiável, ou que o BMS da bateria de lítio está em modo de proteção de descarga, o que provoca mau funcionamento do equipamento. Verifique se a cablagem da bateria está segura, se o disjuntor está fechado e garanta que a comunicação BMS da bateria de lítio está normal.</p>
<p><strong>Código de falha "04" - BatLowEod, alarme de paragem de descarga por subtensão da bateria</strong></p>
<p>Este alarme interrompe automaticamente a descarga quando a tensão da bateria está abaixo da definição de tensão de sobredescarga, para proteger a vida útil da bateria, afetando a saída. Pode ser restabelecido desligando manualmente a alimentação e reiniciando, ou carregando a bateria acima do ponto de recuperação de subtensão.</p>
<p><strong>Código de falha "05" - BatOverCurHw, proteção por hardware contra sobrecorrente da bateria</strong></p>
<p>Trata-se de um mecanismo de proteção forçada que desliga imediatamente a saída quando a corrente da bateria ultrapassa o intervalo permitido pelo hardware. Verifique possíveis curto-circuitos na bateria ou má cablagem que provoque flutuações de corrente.</p>
<p><strong>Código de falha "06" - BatOverVolt, proteção contra sobretensão de carga</strong></p>
<p>Esta proteção é acionada quando a tensão da bateria atinge o ponto de desconexão por sobretensão, para evitar danos por sobrecarga, interrompendo tanto o carregamento solar como o da rede. O equipamento precisa de ser reiniciado manualmente. Se a falha persistir, é necessário verificar se a tensão real da bateria ultrapassa o intervalo nominal. Se necessário, a bateria deve ser descarregada.</p>
<h2>Códigos de falha do lado solar</h2>
<p>As falhas do lado solar estão sobretudo relacionadas com a tensão de entrada, a corrente e a dissipação de calor, afetando diretamente a eficiência de conversão da energia solar do inversor.</p>
<p><strong>Código de falha "09" – SolarVoltHigh, proteção contra sobretensão solar</strong></p>
<p>Se a tensão de entrada solar ultrapassar o valor máximo permitido pelo inversor, a saída de elevação solar para. Verifique se a tensão em circuito aberto do campo solar cumpre os parâmetros do equipamento, sobretudo em ambientes de baixa temperatura, onde deve notar-se a deriva de tensão.</p>
<p><strong>Código de falha "10"–SolarBoostOCSw, proteção por software contra sobrecorrente de elevação</strong></p>
<p>A corrente do circuito Boost solar ultrapassa o valor definido por software. Isto não afeta a saída global, mas reduz a eficiência do carregamento solar. Verifique se há cablagem solar solta ou sombreamento parcial do campo solar a causar corrente anómala.</p>
<p><strong>Código de falha "11" – SolarBoostOCHw, proteção por hardware contra sobrecorrente de elevação</strong></p>
<p>A corrente do circuito de elevação solar ultrapassa o valor definido pelo hardware. Isto não afeta a saída global. Verifique se há curto-circuitos ou mau contacto no circuito de entrada solar.</p>
<p><strong>Código de falha "19" – OverTemperMppt, proteção contra sobretemperatura do dissipador solar</strong></p>
<p>Se a temperatura do dissipador do lado solar ultrapassar 90 °C durante 3 segundos, o carregamento solar é suspenso e retoma automaticamente depois de a temperatura descer. Garanta boa ventilação à volta do equipamento e evite luz solar direta ou filtros de pó obstruídos.</p>
<h2>Códigos de falha do inversor e do circuito central: garantir uma conversão de energia segura</h2>
<p>O circuito do inversor é o componente central da conversão de energia, e os códigos de falha relacionados envolvem frequentemente pontos de risco críticos como tensão, corrente e curto-circuitos.</p>
<p><strong>Código de falha "07" – BusOverVoltHw: proteção por hardware contra sobretensão do barramento</strong></p>
<p><strong>Código de falha "08" – BusOverVoltSw: proteção por software contra sobretensão do barramento</strong></p>
<p>Ambos são causados por tensão anómala do barramento no interior do inversor, o que interrompe a saída. A proteção por hardware deve-se muitas vezes a falha de componentes do circuito, enquanto a proteção por software pode estar relacionada com flutuações da tensão de entrada. Recomenda-se verificar primeiro a estabilidade da alimentação de entrada. Se a falha for recorrente, contacte o serviço pós-venda para testes.</p>
<p><strong>Código de falha "14" – OverloadInverter: proteção contra sobrecarga do inversor</strong></p>
<p>Quando a potência ou a corrente de saída do inversor ultrapassa o intervalo nominal, a proteção é acionada e a saída para. É necessário reduzir a potência da carga, prestando especial atenção à potência de arranque de cargas indutivas como motores e impressoras laser (normalmente 2 a 3 vezes a potência nominal) para evitar funcionamento em sobrecarga.</p>
<p><strong>Código de falha "15" - AcOverCurrHW, proteção por hardware contra sobrecorrente do inversor</strong></p>
<p><strong>Código de falha "16" - AuxDSpReqOffPWM, falha de pedido de desligamento do chip escravo</strong></p>
<p>O primeiro indica que a corrente de saída do inversor ultrapassa o intervalo permitido pelo hardware; o segundo indica uma anomalia de comunicação com o chip de controlo escravo, afetando ambos a saída. Verifique se há curto-circuitos no circuito de saída. Se a falha persistir depois de reiniciar o equipamento, pessoal profissional deve inspecionar os componentes do circuito.</p>
<p><strong>Código de falha "17" - InvShort, proteção contra curto-circuito do inversor</strong></p>
<p>É acionado de imediato quando ocorre um curto-circuito na saída da carga, cortando a tensão CA. Tenta reiniciar a saída após 1 minuto. Se falhar três vezes consecutivas, é necessária resolução manual. Primeiro, desligue a carga e verifique se há danos no isolamento ou curto-circuitos nas linhas de saída.</p>
<p><strong>Código de falha "18" - Bussoftfailed, falha de arranque suave do barramento</strong></p>
<p>O processo interno de arranque suave do barramento do inversor falhou, impedindo o estabelecimento normal da tensão de funcionamento e afetando a saída. Deve-se muitas vezes a componentes anómalos no circuito de arranque. Recomenda-se desligar o equipamento, esperar 5 minutos e reiniciar. Se isto não resultar, contacte o serviço pós-venda para reparação.</p>
<p><strong>Código de falha "20" - OverTemperInv, proteção contra sobretemperatura do dissipador do inversor</strong></p>
<p>Se a temperatura do dissipador do lado do inversor ultrapassar 90 °C durante 3 segundos, o carregamento e a descarga param. Verifique se a ventoinha de arrefecimento funciona normalmente e se há obstruções a bloquear a entrada de ar. Limpe o filtro de pó atempadamente.</p>
<p><strong>Código de falha "21" - FanFail, falha da ventoinha</strong></p>
<p>A deteção por hardware de encravamento, paragem ou outras anomalias da ventoinha afeta a dissipação de calor e aciona a proteção contra sobretemperatura. Depois de desligar, mova manualmente a ventoinha para verificar se há objetos estranhos a bloqueá-la. Se continuar sem funcionar depois de não encontrar objetos estranhos, a ventoinha precisa de ser substituída.</p>
<p><strong>Código de falha "22" - EEPROM, falha de memória</strong></p>
<p>Um funcionamento anómalo do chip que armazena os parâmetros internos impede o equipamento de ler corretamente os parâmetros de configuração, afetando o funcionamento. Contacte o serviço pós-venda para reposição de parâmetros ou reparação do chip. Não o desmonte por conta própria.</p>
<h2>Códigos de falha relacionados com a operação em paralelo: adaptação a cenários de colaboração multiunidade</h2>
<p>Quando o inversor híbrido paralelo Xindun funciona em paralelo com várias unidades, podem surgir os seguintes códigos de falha, sobretudo relacionados com comunicação, cablagem e configuração de parâmetros.</p>
<p><strong>Código de falha "33" – CtrlCanCommErr: falha de comunicação CAN de controlo paralelo</strong></p>
<p><strong>Código de falha "34" – CanCommFault: falha de comunicação CAN paralela</strong></p>
<p>Uma comunicação anómala no barramento de controlo ou no barramento CAN durante a operação em paralelo faz falhar a colaboração multiunidade. Verifique se os cabos de comunicação paralela estão bem ligados, garantindo que os cabos estão corretamente ligados (uma saída e uma entrada), sem folgas nem mau contacto.</p>
<p><strong>Código de falha "35" – ParaAddrEm: erro de definição do ID paralelo (endereço de comunicação)</strong></p>
<p>Conflitos nos endereços de comunicação de várias unidades durante a operação em paralelo afetam a sincronização do sinal. Reponha os IDs de cada unidade em modo de espera, garantindo que o endereço está no intervalo de 1-6 e não está duplicado.</p>
<p><strong>Código de falha "37" – ParaShareCumErr: falha de partilha de corrente em paralelo</strong></p>
<p>Uma distribuição desigual da corrente de saída entre várias unidades afeta a estabilidade do sistema paralelo. Verifique se a secção e o comprimento dos cabos de cada unidade são consistentes, para garantir uma distribuição equilibrada da carga.</p>
<p><strong>Código de falha "38" – ParaBattVoltDiff: grande diferença de tensão da bateria em modo paralelo</strong></p>
<p>A diferença de tensão entre as baterias ligadas a todos os inversores em paralelo ultrapassa o intervalo permitido, provocando mau funcionamento do sistema. Garanta que todos os equipamentos estão ligados ao mesmo banco de baterias e que os parâmetros de cablagem da bateria são consistentes.</p>
<p><strong>Código de falha "39" – ParaAcSrcDiff: fonte de entrada CA inconsistente em modo paralelo</strong></p>
<p>Fontes de entrada CA diferentes para várias unidades podem danificar o equipamento. Unifique a fonte de entrada CA e garanta que a fase e a tensão de entrada CA de todos os inversores em paralelo são consistentes.</p>
<p><strong>Código de falha "42" – SysFw VersionDiff: versão de programa paralelo inconsistente</strong></p>
<p>Versões de firmware inconsistentes entre unidades afetam o funcionamento colaborativo. Atualize todos os equipamentos em paralelo para a mesma versão de firmware e depois reinicie o sistema paralelo.</p>
<h2>Comunicação BMS e outros códigos de falha: cobertura de anomalias de funções auxiliares</h2>
<p><strong>Código de falha "58" – BMSComErr, falha de comunicação BMS</strong></p>
<p>A comunicação do inversor com o BMS da bateria de lítio está interrompida ou anómala. Isto não afeta a saída básica, mas faz falhar a função de gestão da bateria. Verifique se a cablagem da porta RS485-2 está correta e selecione o protocolo BMS compatível com a bateria de lítio no item de definição 33.</p>
<p><strong>Código de falha "59" – BMSErr, erro BMS</strong></p>
<p>O próprio BMS da bateria de lítio deteta uma falha e reporta-a. Verifique o estado da bateria de lítio e exclua anomalias internas da bateria.</p>
<p><strong>Código de falha "60" – BMSUnderTem, alarme de baixa temperatura BMS</strong></p>
<p><strong>Código de falha "69" – BMSOverTem, alarme de sobretemperatura BMS</strong></p>
<p>A temperatura da bateria de lítio está abaixo ou acima do intervalo de funcionamento permitido. Isto apenas aciona um alarme e não afeta a saída. Ajuste a temperatura do ambiente de instalação da bateria para evitar funcionamento a temperaturas extremas.</p>
<p><strong>Código de falha "23" – ModelNumErr, definição incorreta do modelo</strong></p>
<p>A configuração do parâmetro de modelo do inversor não corresponde ao modelo real, o que afeta o funcionamento normal. É necessário contactar o serviço pós-venda para verificar os parâmetros do modelo e reconfigurar.</p>
<p><strong>Código de falha "26" – Rlyshort: corrente inversa da saída CA do inversor a fluir para a saída CA de bypass</strong></p>
<p>Isto é causado por um relé de saída CA preso. Se a falha persistir depois de reiniciar o equipamento, contacte o serviço pós-venda para reparar o relé.</p>
<p><strong>Código de falha "28" – LinePhaseErr: erro de fase da entrada da rede</strong></p>
<p>A fase de entrada da rede é inconsistente com a fase de saída CA, o que afeta a ligação à rede ou a carga da rede. Garanta que as fases de entrada e saída CA coincidem. Se a saída estiver em modo de fase dividida, a entrada também deve ser configurada em conformidade.</p>
<p>Quando ocorre uma falha ao usar o inversor híbrido paralelo Xindun, os utilizadores podem primeiro identificar o tipo de falha verificando o indicador de falha (luz FLUAT vermelha intermitente) e o código de falha, para evitar operações às cegas.</p>
<p>Se os métodos acima não resolverem a falha, ou se o código de falha se repetir, recomenda-se registar o código de falha, o ambiente de funcionamento do equipamento e a hora da ocorrência, e contactar o vendedor ou o fabricante para apoio técnico.</p>
<p>No uso diário, a Xindun recomenda manutenção regular do equipamento (como limpar o filtro de pó e verificar a cablagem) para reduzir a probabilidade de falhas e garantir que o equipamento continua a desempenhar com eficiência as funções de conversão e armazenamento de energia solar.</p>
<p>O acima é a análise das funções de falha dos inversores híbridos paralelos. Então, que soluções de proteção oferecemos?</p>
<h2>Que funções de proteção tem o inversor híbrido paralelo?</h2>
<p>No sistema solar, o inversor, como equipamento central de conversão e distribuição de energia, afeta diretamente a eficiência de utilização da energia, a vida útil do equipamento e a segurança elétrica do utilizador. Tomando o inversor híbrido Xindun como exemplo, este inversor dispõe de 14 funções centrais de proteção em todos os cenários, construindo uma barreira de segurança abrangente desde a entrada solar e o armazenamento da bateria até à interação com a rede e à saída da carga, permitindo aos utilizadores usufruir de energia verde sem se preocuparem com falhas do equipamento e riscos de segurança.</p>
<p>Então, que funções de proteção oferece o inversor híbrido paralelo Xindun?</p>
<h2>Proteção solar</h2>
<p>A saída do campo solar é suscetível a fatores ambientais como a luz solar e a temperatura. Flutuações de tensão e corrente podem danificar os componentes centrais do inversor.</p>
<p>O inversor híbrido paralelo dispõe de proteção tripla na extremidade de entrada solar, garantindo um processo de conversão de energia solar estável e fiável.</p>
<p><strong>Proteção de limitação de corrente solar:</strong> quando a corrente ou a potência de carga do campo solar ultrapassa o valor nominal do inversor, este carrega automaticamente no valor nominal de corrente e potência para evitar impactos de sobrecarga, garantindo a eficiência de conversão e prevenindo danos por sobreaquecimento dos componentes.</p>
<p><strong>Proteção contra sobretensão solar:</strong> se a tensão solar ultrapassar o valor máximo permitido pelo hardware, o inversor reporta uma falha e interrompe a elevação da tensão solar para produzir uma onda CA senoidal, mitigando na origem o risco de rutura por sobretensão.</p>
<p><strong>Proteção contra carga inversa noturna:</strong> à noite, quando não há luz solar, a tensão da bateria pode ser superior à tensão do módulo solar. Nesse caso, a função de proteção ativa-se automaticamente, impedindo que a bateria descarregue de volta para o módulo solar, evitando perda de energia e degradação da vida útil da bateria.</p>
<h2>Proteção da bateria: salvaguardar o núcleo do armazenamento de energia e prolongar a vida útil</h2>
<p>Como chave do armazenamento de energia do sistema, o estado de carga e descarga da bateria afeta diretamente a autonomia e a segurança globais. O inversor oferece várias camadas de proteção para a bateria, equilibrando segurança e durabilidade:</p>
<p><strong>Proteção contra sobretensão da bateria:</strong> quando a tensão da bateria atinge o ponto de corte por sobretensão, o circuito de carga entre a energia solar e a rede é automaticamente cortado para evitar que a sobrecarga provoque inchaço, fuga ou outros danos na bateria, prolongando assim a vida útil.</p>
<p><strong>Proteção contra subtensão da bateria:</strong> quando a tensão da bateria desce até ao ponto de corte por baixa tensão, a descarga da bateria para automaticamente para evitar danos na estrutura interna por descarga profunda, garantindo a vida útil em ciclos.</p>
<p><strong>Proteção contra sobrecorrente da bateria:</strong> se a corrente de descarga da bateria ultrapassar o intervalo permitido pelo hardware, o equipamento desliga instantaneamente a saída e interrompe a descarga, evitando eficazmente os riscos de flutuações de corrente causados por curto-circuitos, má cablagem, etc.</p>
<h2>Proteção da rede elétrica</h2>
<p>Nos cenários em que o inversor está ligado à rede, as flutuações de tensão e frequência da rede podem afetar o funcionamento do equipamento. O inversor garante um funcionamento seguro através de monitorização precisa e resposta rápida:</p>
<p><strong>Proteção contra sobretensão da entrada da rede:</strong> quando a tensão de cada fase da rede ultrapassa 280 Vca, o carregamento pela rede é imediatamente interrompido e a saída do inversor é comutada, para evitar que as flutuações da rede impactem o equipamento e a carga.</p>
<p><strong>Proteção contra subtensão da entrada da rede:</strong> quando a tensão de cada fase da rede está abaixo de 170 Vca, o carregamento pela rede é imediatamente interrompido e a saída do inversor é comutada, para evitar que as flutuações da rede impactem o equipamento e a carga.</p>
<p><strong>Proteção contra corrente CA inversa:</strong> impede que a energia CA gerada pelo inversor com bateria regresse à entrada CA de bypass, evitando interferência mútua entre a rede e o equipamento.</p>
<p><strong>Proteção contra erro de cablagem do bypass:</strong> se as fases das duas entradas de bypass forem inconsistentes com as fases individuais do inversor, o equipamento fica impedido de comutar para o bypass, prevenindo eficazmente riscos de segurança como perda de alimentação da carga e curto-circuitos, e garantindo a segurança do equipamento e da carga em caso de erro de cablagem.</p>
<h2>Proteção de saída e do circuito central</h2>
<p>Do circuito central do inversor até à carga terminal, as funções de proteção são aplicadas em todo o percurso, mitigando vários riscos e enfrentando perigos comuns como curto-circuitos, sobrecargas e sobretemperatura:</p>
<p><strong>Proteção contra curto-circuito da saída CA:</strong> quando ocorre uma falha de curto-circuito no terminal de saída da carga, a tensão CA de saída é imediatamente cortada. A saída retoma após 1 minuto. Se o terminal de carga de saída continuar em curto-circuito após 3 tentativas, a falha de curto-circuito deve ser eliminada antes de voltar a ligar manualmente para restabelecer a saída normal.</p>
<p><strong>Proteção contra sobrecarga:</strong> depois de a proteção contra sobrecarga ser acionada, o inversor retoma a saída após 3 minutos. Cinco sobrecargas consecutivas desligam a saída até o inversor reiniciar. (102% &lt; Carga &lt; 110%) ± 10%: erro, a saída desliga após 5 minutos. (110% &lt; Carga &lt; 125%) ± 10%: erro reportado e a saída desliga após 10 segundos. Carga &gt; 125% ± 10%: erro reportado, a saída desliga após 5 segundos.</p>
<p><strong>Proteção contra sobretemperatura do dissipador:</strong> quando a temperatura interna do inversor fica demasiado alta, o inversor interrompe o carregamento e a descarga. Quando a temperatura desce para um intervalo seguro, o inversor retoma automaticamente o carregamento, evitando o envelhecimento ou a queima de componentes centrais por sobreaquecimento.</p>
<p><strong>Proteção contra sobrecorrente do bypass:</strong> o disjuntor integrado de proteção contra sobrecorrente da entrada CA desliga rapidamente o circuito com falha quando a corrente de bypass é anómala, proporcionando dupla proteção de segurança ao equipamento e à rede.</p>
<p><strong>Proteção contra erro de cablagem do bypass:</strong> quando as fases das duas entradas de bypass são diferentes das fases do inversor, a máquina impede o bypass, evitando perda de alimentação da carga ou curto-circuitos quando o bypass é ativado.</p>
<div style="overflow: auto;"><table border="1" cellspacing="0" style="width: 750px;">
<tbody>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img1}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido paralelo HP PLUS+ 10KW/12KW</p>
<p>Este inversor suporta operação em paralelo, monofásica ou trifásica, com um máximo de seis unidades ligadas em paralelo para responder a diferentes necessidades de expansão de potência. Além disso, os utilizadores podem personalizar as definições de carga e descarga por horário de utilização de acordo com os hábitos reais de consumo, aproveitando eficazmente a geração solar.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: right;"><p>{img2}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido paralelo da série HU 10KW/12KW</p>
<p>Suporta a configuração de entrada e saída de fase dividida, ou de entrada e saída monofásica no padrão EUA, adequado aos requisitos de dupla tensão dos EUA. Também suporta operação em paralelo de 6 unidades em configurações monofásicas ou trifásicas, adequado a projetos de potência flexíveis e expansíveis.</p>
</td>
</tr>
</tbody>
</table></div>
<p>As funções de proteção do inversor híbrido paralelo Xindun garantem eficazmente o funcionamento estável da saída e do circuito central, assegurando a operação segura e fiável do inversor e proporcionando uma garantia sólida para a segurança elétrica do utilizador e o uso prolongado do equipamento.</p>
<p>As anteriores são as falhas comuns e as funções de proteção do inversor híbrido paralelo. Se tiver mais questões, não hesite em contactar a Xindun Power.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/what-the-best-split-phase-solar-inverter-matters-for-solar-system.html",
        "title_en": "What the Best Split Phase Solar Inverter Matters for Solar System?",
        "title_pt": "Por que o melhor inversor solar de fase dividida importa para o sistema solar?",
        "seo_title_pt": "Por que o melhor inversor solar de fase dividida importa para o sistema solar?",
        "focuskw_pt": "inversor solar de fase dividida",
        "description_pt": (
            "O inversor solar de fase dividida da série HU da Xindun Power suporta carga e descarga flexíveis por horário de utilização "
            "e pode ligar até seis unidades em paralelo, sendo a melhor escolha para o mercado latino-americano."
        ),
        "body_html": """
<p>Olá a todos, as folhas douradas de ácer simbolizam a chegada do outono, e gostaríamos de lembrar com carinho que se agasalhem.</p>
<p>Neste outono, a Xindun Power lançou dois novos e excelentes inversores solares de fase dividida. Vamos escrever uma série de artigos a apresentá-los. Aqui, apresentamos primeiro as funções populares do inversor de fase dividida.</p>
<p>Vamos concentrar-nos nas necessidades dos utilizadores do mercado das Américas:</p>
<p>Em países sul-americanos como Honduras, Venezuela, Colômbia e México, os preços da eletricidade da rede nacional diferem entre o dia e a noite. O consumo de eletricidade é mais elevado durante o dia, resultando em preços mais altos, enquanto o consumo é mais baixo à noite, levando a preços mais baixos. Por isso, os utilizadores querem inversores solares que possam ser configurados para: durante o dia, por exemplo das 8h às 18h, usar continuamente energia solar ou da bateria, sem usar a energia da rede; e à noite, por exemplo das 18h às 7h, usar continuamente a energia da rede e, ao mesmo tempo, carregar a bateria.</p>
<p>Por outro lado, na América do Sul, as cargas abaixo de 2 kW usam 110 Vca, enquanto as cargas acima de 2 kW usam 220 Vca. À medida que os utilizadores residenciais acrescentam membros da família ou se mudam para casas maiores, as cargas domésticas aumentam, e desejam inversores solares com capacidade de expansão: a possibilidade de ligar diretamente em paralelo outro inversor do mesmo modelo para alimentar a nova carga, sem necessidade de comprar um inversor maior.</p>
<p>A Xindun Power realizou uma investigação aprofundada das necessidades do mercado sul-americano ao longo de dois anos. Ambas estas exigências de mercado podem ser perfeitamente respondidas pelas novas funções do nosso mais recente inversor solar de fase dividida da série HU:</p>
<p>1. O inversor solar de fase dividida da série HU (doravante designado HU) pode ser configurado com quatro períodos de carga e quatro períodos de descarga da bateria, satisfazendo plenamente o primeiro requisito dos utilizadores nas Américas.</p>
<p>2. O inversor solar de fase dividida da série HU pode ligar até seis inversores em paralelo, quer se trate de ligação paralela com saída monofásica de 110 V, saída de fase dividida de 220 V, ou até ligação paralela com saída trifásica de 220 V.</p>
<p>O novo inversor solar de fase dividida da série HU tem muitas funções novas entusiasmantes. Neste artigo partilhamos duas das perguntas mais frequentes dos utilizadores. Fique atento ao nosso próximo artigo.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/what-happens-if-you-connect-too-many-solar-panels-to-inverter.html",
        "title_en": "What Happens If You Connect Too Many Solar Panels to Inverter?",
        "title_pt": "O que acontece se ligar demasiados painéis solares ao inversor?",
        "seo_title_pt": "O que acontece se ligar demasiados painéis solares ao inversor?",
        "focuskw_pt": "painéis solares e inversor",
        "description_pt": (
            "O número de painéis solares ligados ao inversor, seja demasiado ou insuficiente, afeta diretamente a eficiência e a segurança do sistema. "
            "O número de painéis solares deve corresponder à capacidade do inversor."
        ),
        "body_html": """
<p>Olá a todos, a Xindun Power está de volta. O trabalho tem sido incrivelmente stressante ultimamente, por isso fomos fazer caminhada e termas com os colegas. Viajar com as pessoas de quem mais gosta foi incrivelmente agradável. Depois de todo o desagrado se dissipar, sentiu-se como uma bateria recarregada, cheia de energia.</p>
<p>Falando de carregamento, quantos painéis solares tem o seu sistema solar off-grid? Já pensou no número ideal de painéis?</p>
<p>Como a Xindun Power já referiu, de um modo geral a potência total dos painéis solares deve rondar 66% da potência máxima de saída do inversor, o que é uma proporção adequada para a maioria das casas. Por exemplo, um sistema solar de 10 kW seria adequado para painéis solares de 6600 W. Se quiser mais, recomendamos um máximo de 120% - 150% da potência máxima de saída do inversor.</p>
<p>Um cliente fez-nos duas perguntas: quais são os efeitos de ter demasiados ou poucos demais painéis solares no inversor?</p>
<p>Vamos considerar primeiro o caso de demasiados painéis solares. Por exemplo, se tiver um inversor de 10 kW e acrescentar MPPT para levar a potência total dos painéis solares a 20 kW (por exemplo, 40 unidades de painéis de 500 W), isto danifica o inversor? Não, porque o inversor tem uma função integrada de “clipping” para a potência solar que entra. Mesmo que a potência solar de entrada seja 20 kW, o inversor só receberá 10 kW e enviá-los-á para a carga. O inversor desperdiçará qualquer excedente de potência solar. É como um balde com um orifício no nível máximo de água. Quando o nível de água atinge o máximo mas continua a subir, o excesso sai pelo orifício, garantindo que a quantidade de água no balde só chega à capacidade. No entanto, é importante notar que, embora os inversores tenham proteção contra sobrepotência, não protegem contra sobretensão ou sobrecorrente. Ao ligar painéis solares em série ou em paralelo, devem ser instalados estritamente dentro da tolerância MPPT do inversor. Se a tensão ou a corrente de entrada solar ultrapassar as tolerâncias do inversor, as placas de potência do inversor podem romper-se instantaneamente e ficar irreparáveis.</p>
<p>E se tiver poucos demais painéis solares? A resposta é óbvia: se a potência solar não chegar para a carga, o inversor usará a rede ou a bateria para compensar, anulando na prática o objetivo de poupar nos custos de eletricidade. Por isso, aconselhamos a gastar o que deve ser gasto. Caso contrário, não obterá o que pretende.</p>
<p>Bem, concluímos mais um capítulo de conhecimento sobre inversores. Se quiser saber mais sobre inversores, junte-se à equipa da Xindun Power para explorarmos juntos.</p>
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
