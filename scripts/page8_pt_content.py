#!/usr/bin/env python3
"""Portuguese reader-facing copy for xindun-power news page 8.

Listing: https://www.xindun-power.com/news/8.html
The WordPress title is already the page H1; do not prepend an 18pt title in the body.
Featured images stay out of the body. Extra images use {img1}, {img2}, ...
"""

from __future__ import annotations

import re

ARTICLES = [
    {
        "source_url": "https://www.xindun-power.com/faq/what-is-pure-sine-wave-combined-inverter-charger.html",
        "title_en": "What Is Pure Sine Wave Combined Inverter & Charger?",
        "title_pt": "O que é o inversor e carregador combinado de onda senoidal pura?",
        "seo_title_pt": "O que é o inversor e carregador combinado de onda senoidal pura?",
        "focuskw_pt": "inversor e carregador combinado de onda senoidal pura",
        "description_pt": (
            "O inversor e carregador combinado de onda senoidal pura é um equipamento de energia que integra "
            "as funções de inversor e de carregamento. Consegue converter de forma estável a corrente contínua "
            "em corrente alternada de elevada qualidade, ao mesmo tempo que gere de forma inteligente o "
            "carregamento da bateria para garantir o funcionamento eficiente do sistema."
        ),
        "body_html": """
<p>Cada vez mais famílias instalam sistemas de armazenamento de energia solar para atenuar a subida dos preços da eletricidade, os entusiastas de autocaravanas procuram a «liberdade elétrica» ao ar livre e as empresas precisam urgentemente de energia de reserva estável para reduzir as perdas causadas por cortes de energia. Os equipamentos eficientes de conversão e armazenamento de energia são a chave para resolver os problemas de fornecimento elétrico. Os clientes também exigem cada vez mais estabilidade e continuidade do sistema de energia.</p>
<p>O inversor e carregador combinado de onda senoidal pura está a tornar-se um componente crucial do sistema de alimentação. Integra as funções de inversor e de carregamento da bateria num único equipamento, garantindo uma saída de onda senoidal pura e mantendo a simplicidade do sistema e uma gestão coordenada da energia. Então, porque é que a procura destes sistemas solares inteligentes está a crescer? A Xindun apresenta abaixo uma análise detalhada:</p>
<h2>O que é o inversor e carregador combinado de onda senoidal pura?</h2>
<p>O inversor e carregador combinado de onda senoidal pura é um sistema de energia que integra o inversor e o carregador num único equipamento, realizando tanto as tarefas centrais de conversão de energia como a gestão da bateria. O inversor converte principalmente a corrente contínua (CC) armazenada nas baterias ou proveniente da energia solar em corrente alternada (CA) coerente com a alimentação da rede, usada para alimentar eletrodomésticos, equipamentos industriais ou cargas críticas. A função do carregador é fornecer um carregamento estável, seguro e inteligente ao conjunto de baterias quando recebe energia da rede ou de um gerador a gasóleo, disponibilizando energia de reserva. O inversor e carregador combinado de onda senoidal pura apresenta uma elevada integração, não exige equipamento adicional, simplifica a cablagem e ocupa menos espaço. Oferece também uma sinergia superior na conversão de energia, reduzindo eficazmente as perdas. Quer se liguem painéis solares e baterias a um sistema doméstico de armazenamento de energia, quer se alimentem aparelhos e se recarreguem baterias de armazenamento durante o campismo, fornece energia estável.</p>
<p>Utiliza um desenho de saída de onda senoidal pura, o que significa que a forma de onda de saída é coerente com a corrente alternada padrão da rede, com uma forma de onda suave e baixa distorção. Quer seja usado em cargas indutivas como frigoríficos, aparelhos de ar condicionado e bombas de água, quer em equipamentos eletrónicos de precisão como computadores, equipamentos de comunicações e dispositivos médicos, a saída de onda senoidal pura reduz o ruído e o aquecimento, prolonga a vida útil do equipamento e diminui o risco de falhas do sistema causadas por flutuações de tensão ou distorção da forma de onda.</p>
<p>Este é o inversor e carregador combinado de onda senoidal pura recomendado pela Xindun?</p>
<h2>Inversor e carregador da série DF</h2>
<p>{img1}</p>
<p>Potência disponível: 1KW / 1.5KW / 2KW / 3KW / 4KW / 5KW / 6KW / 7KW / 8KW / 10KW 12KW</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Desenho de baixa frequência e saída de onda senoidal pura, fornecendo corrente alternada estável e de elevada qualidade a eletrodomésticos e cargas industriais.</p>
<p>2. Ecrãs LCD internos e externos duplos, com ecrã externo opcional e ligar/desligar com um toque, para uma operação intuitiva e fácil.</p>
<p>3. Controlador solar MPPT incorporado opcional para um carregamento solar eficiente e uma melhor eficiência energética.</p>
<p>4. Corrente de carga da rede ajustável de 0-30 A, com configuração flexível com base na capacidade da bateria para uma gestão de carga personalizada.</p>
<p>5. Suporta entrada de gerador a gasóleo ou a gasolina, adaptando-se a ambientes elétricos complexos e adversos.</p>
<p>6. O controlo central utiliza um chip microprocessador dedicado, com elevada velocidade de cálculo e funcionamento estável e fiável do sistema.</p>
<p>7. Modos de funcionamento ajustáveis, incluindo prioridade à rede e prioridade ao inversor, adaptando-se a vários cenários de alimentação.</p>
<p>8. Ideal para veículos móveis e cenários de alimentação ao ar livre, como autocaravanas, food trucks, barcos e campismo, fornecendo energia segura e fiável.</p>
<p>9. Função adicional de consulta de códigos de falha para monitorização em tempo real do estado de funcionamento do equipamento e resolução rápida de problemas.</p>
<h2>Inversor e carregador da série LS</h2>
<p>{img2}</p>
<p>Potência disponível: 1KW / 1.5W / 2KW / 3KW / 4KW / 5KW / 6KW</p>
<p>Saída: CA 110/120/220/230/240 V</p>
<p>Características:</p>
<p>1. Uma estrutura de transformador toroidal de baixas perdas proporciona maior eficiência do inversor e produz uma saída de onda senoidal pura de elevada qualidade, garantindo uma alimentação estável e segura para responder às necessidades de equipamentos de precisão.</p>
<p>2. Suporta saída de tensão em fase dividida de 110 Vca e 220 Vca ou 120 V e 240 Vca.</p>
<p>3. A potência de pico no arranque atinge mais de três vezes a potência nominal, lidando facilmente com cargas indutivas e oferecendo um desempenho fiável.</p>
<p>4. Suporta entrada de gerador a gasóleo ou a gasolina, garantindo um funcionamento estável mesmo em redes instáveis ou em zonas remotas.</p>
<p>5. A corrente de carga da rede é ajustável de 0 a 30 A, com três modos de funcionamento selecionáveis, permitindo aos utilizadores mudar facilmente entre diferentes modos de acordo com o ambiente e os requisitos da carga.</p>
<p>6. Concebido tanto para aplicações industriais como residenciais, o desenho de montagem na parede ocupa pouco espaço, facilita a instalação e adequa-se a várias aplicações.</p>
<p>8. Uma nova função de consulta de códigos de falha ajuda os utilizadores a monitorizar o estado de funcionamento em tempo real, a localizar rapidamente problemas e a melhorar a eficiência operacional.</p>
<h2>Inversor e carregador da série ESS-Li</h2>
<p>{img3}</p>
<p>Potência disponível: 300W / 600W / 1.2KW / 2.2KW / 3KW / 5KW / 6KW / 7KW</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V, CC 5 V/12 V</p>
<p>Características:</p>
<p>1. Instalação fácil e eficiente, integrando o controlador solar MPPT, o inversor e a bateria de lítio numa só unidade e reduzindo a complexidade da cablagem.</p>
<p>2. Desenho compacto e esteticamente agradável, com interfaces de saída práticas, incluindo USB, CC e tomada CA, para uma utilização versátil.</p>
<p>3. Funções de proteção incorporadas abrangentes, incluindo sobretensão, sobretemperatura, sobrecarga e proteção BMS da bateria de lítio, garantem a segurança e a fiabilidade do equipamento e da bateria.</p>
<p>4. Suporta monitorização por WiFi ou aplicação móvel para acompanhar em tempo real o estado de funcionamento do sistema e o consumo de energia.</p>
<p>5. Capacidades flexíveis de armazenamento de energia, com três modos de carregamento: geração solar, geradores a gasóleo/gasolina e rede elétrica, adaptando-se a diversas necessidades de alimentação.</p>
<h2>Inversor e carregador da série ESS</h2>
<p>{img4}</p>
<p>Potência disponível: 500W / 1KW / 2KW / 3KW / 5KW / 6KW / 7KW</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V, CC 5 V/12 V</p>
<p>Características:</p>
<p>1. O regulador de tensão AVR incorporado garante uma saída contínua e estável de onda senoidal pura.</p>
<p>2. O desenho integrado combina o inversor, a bateria de chumbo-ácido e o controlador PWM/MPPT num único equipamento, simplificando a arquitetura do sistema.</p>
<p>3. Várias interfaces de saída, com suporte de CA, CC 12 V e CC 5 V, respondem a diversas necessidades de energia.</p>
<p>4. A saída de potência de pico tripla oferece excelente capacidade de carga para cargas com elevada corrente de arranque.</p>
<p>5. A nova função de consulta de códigos de falha monitoriza o estado de funcionamento do sistema em tempo real para uma resolução rápida de problemas.</p>
<p>6. Três modos de funcionamento ajustáveis: prioridade CA, modo ECO e modo de prioridade FV, permitindo uma comutação flexível de acordo com diferentes cenários.</p>
<p>7. Equipado com um regulador de bypass da rede e um carregador da rede, alcançando uma sinergia eficiente entre a rede e as fontes de energia de reserva.</p>
<p>8. Gama ajustável da corrente de carga CA da rede de 0–30 A para uma gestão flexível da bateria.</p>
<h2>Onde é adequado o inversor e carregador combinado de onda senoidal pura?</h2>
<p>O nosso inversor e carregador combinado de onda senoidal pura reúne a elevada compatibilidade e o desempenho estável da saída de onda senoidal pura, juntamente com as vantagens integradas de «inversor + carregador». Tem sido amplamente adotado em várias aplicações, incluindo casas, zonas ao ar livre, aplicações comerciais e industriais e zonas remotas, tornando-se um equipamento central de alimentação em diversos cenários. Em aplicações residenciais e comerciais, fornece energia fiável para as necessidades domésticas diárias e também acomoda flutuações da rede e cortes de energia, garantindo o funcionamento regular dos eletrodomésticos. Em ambientes off-grid como viagens de autocaravana, campismo ao ar livre e trabalho de campo, pode ser combinado com baterias de armazenamento de energia para uma alimentação flexível. Suporta vários métodos de carregamento para responder a diversas necessidades de energia em movimento. Em aplicações comerciais e industriais, o inversor e carregador serve como fonte de energia de reserva para equipamentos de precisão, sistemas de emergência e equipamentos críticos de produção, garantindo o funcionamento contínuo durante cortes de energia e minimizando as perdas. Mesmo em ambientes elétricos complexos, fornece soluções de energia estáveis, fiáveis e eficientes, ajudando os utilizadores a enfrentar desafios energéticos em diversos cenários.</p>
<p>A Xindun é um fabricante líder de inversores e carregadores. Todos os nossos inversores utilizam saída de onda senoidal pura, garantindo maior compatibilidade, um funcionamento mais estável dos aparelhos e uma vida útil mais longa do sistema. Fornecem energia segura e fiável mesmo a equipamentos delicados ou cargas indutivas. Quer se trate de casas ou empresas, oferecemos produtos e soluções de alimentação adaptados a necessidades energéticas específicas. Também disponibilizamos serviços de personalização OEM/ODM.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/can-solar-panel-be-connected-directly-to-inverter.html",
        "title_en": "Can Solar Panel Be Connected Directly to Inverter?",
        "title_pt": "O painel solar pode ser ligado diretamente ao inversor?",
        "seo_title_pt": "O painel solar pode ser ligado diretamente ao inversor?",
        "focuskw_pt": "painel solar ligado diretamente ao inversor",
        "description_pt": (
            "A possibilidade de ligar painéis solares diretamente ao inversor depende de a tensão e a potência "
            "estarem perfeitamente correspondidas, bem como do tipo de sistema e das condições ambientais."
        ),
        "body_html": """
<p>Um sistema solar é normalmente constituído por painel solar, controlador solar, inversor, bateria e caixa combinadora, e cada componente desempenha um papel diferente. Recebemos muitas perguntas de distribuidores: ao construir um sistema solar, o painel solar pode ser ligado diretamente ao inversor sem ligar a bateria? Muitos utilizadores perguntam: «Instalei um painel solar em casa. Depois de comprar o painel solar e o inversor, posso omitir o controlador, a caixa combinadora e outros acessórios e ligar o painel solar e o inversor diretamente?» Ou «Não seria mais conveniente e económico construir um pequeno sistema solar temporário no estaleiro com menos componentes?» Muitas pessoas esperam poupar dinheiro e passos ao simplificar o processo de ligação, mas receiam que a «ligação direta» danifique o equipamento, afete a geração de energia e até traga riscos de segurança. Hoje, a Xindun analisa se o painel solar pode ser ligado diretamente ao inversor sem ligar o controlador solar:</p>
<h2>O painel solar pode ser ligado diretamente ao inversor para fornecer energia?</h2>
<p>Resposta: Sim, mas o método de ligação depende da situação concreta.</p>
<p>A eletricidade gerada pelos painéis solares é corrente contínua (CC), cuja tensão e corrente variam drasticamente com fatores ambientais como a intensidade da luz solar e a temperatura. No entanto, as nossas casas e a rede elétrica usam geralmente corrente alternada (CA), que tem requisitos rigorosos de tensão e frequência. A função principal do inversor é converter a CC instável em CA estável para a carga. Os parâmetros de entrada CC do inversor devem corresponder à saída CC do painel solar; caso contrário, a eficiência pode diminuir ou o equipamento pode até ficar danificado.</p>
<p>No entanto, os inversores são normalmente usados em conjunto com o controlador solar, um dispositivo eletrónico que controla o carregamento da bateria. A sua função principal é proteger a bateria contra sobrecarga e sobredescarga e regular a tensão e a corrente de saída do painel solar. Ligar diretamente um painel solar ao inversor sem controlador solar pode sobrecarregar o inversor, danificar o equipamento e constituir um risco de segurança.</p>
<h2>Quando pode um painel solar ser ligado diretamente ao inversor?</h2>
<p>A compatibilidade de tensão e a correspondência de potência são fatores-chave na ligação direta. Como tensões excessivamente altas ou baixas podem danificar o equipamento, a tensão de um painel solar não é um valor fixo, mas varia significativamente com a intensidade da luz e a temperatura ambiente. Com luz solar forte e temperaturas baixas, a tensão sobe (por exemplo, a tensão ao meio-dia no verão é cerca de 30% superior à de um dia nublado); com luz solar fraca e temperaturas altas, a tensão desce. O inversor, por outro lado, tem requisitos rigorosos de tensão de entrada e normalmente indica a gama de tensão de entrada (para sistemas off-grid). A ligação direta só é possível se forem cumpridas as três condições seguintes:</p>
<p>A. A tensão nominal de funcionamento do painel (a tensão durante a geração normal de energia) deve situar-se dentro da gama de tensão de entrada do inversor;</p>
<p>B. A tensão de circuito aberto do painel (a tensão mais elevada quando não está ligado a uma carga) sob luz solar extrema e temperaturas baixas não deve exceder a tensão máxima de entrada do inversor; caso contrário, pode danificar os componentes internos do inversor;</p>
<p>C. A tensão mínima de funcionamento do painel com pouca luz solar e temperaturas altas não deve descer abaixo da tensão mínima de arranque do inversor; caso contrário, o inversor não arranca e a geração de energia fica indisponível.</p>
<p>Além disso, a ligação direta é possível se for exigida a correspondência de potência. A potência nominal de entrada do inversor deve corresponder à potência total instalada dos painéis solares; caso contrário, a geração de energia do sistema pode ser desperdiçada ou o equipamento pode ficar danificado. Aplicam-se as seguintes recomendações:</p>
<p>A. A potência total dos painéis deve ser ≤ 1,2 vezes a potência nominal de entrada do inversor para evitar sobrecarga. Por exemplo, para um inversor de 3 kW, a potência total dos painéis não deve exceder 3,6 kW.</p>
<p>B. A potência total dos painéis deve ser ≥ 0,8 vezes a potência nominal de entrada do inversor para evitar baixa eficiência do inversor devido a funcionamento em vazio. Por exemplo, para um inversor de 3 kW, a potência total dos painéis deve ser pelo menos 2,4 kW.</p>
<p>Então, quando é que os painéis solares não devem ser ligados diretamente ao inversor?</p>
<p>Para poupar custos ao montar um sistema, muitas vezes não recomendamos ligar diretamente os painéis solares ao inversor. Ligá-los nestas condições pode provocar sobrecarga do inversor, disparos frequentes ou danos, redução da eficiência de geração, carga e descarga anómalas da bateria e até riscos de segurança. A ligação direta não é permitida nas quatro situações seguintes:</p>
<p>1. Incompatibilidade de tensão: quer a tensão exceda o limite superior após a ligação em série, quer fique abaixo da tensão de arranque, ligar à força o painel solar e o inversor pode fazer o inversor apresentar um erro e deixar de funcionar, ou até queimar a placa de circuito.</p>
<p>2. Sistema off-grid com bateria de armazenamento de energia: se o sistema incluir bateria, por exemplo um sistema doméstico off-grid que precisa de armazenar energia para uso noturno, o controlador solar deve ser ligado primeiro. O controlador solar estabiliza a tensão de saída do painel solar, impedindo que as flutuações de tensão danifiquem a bateria, e também protege a bateria contra sobrecarga ou sobredescarga. Se o controlador solar for contornado e a ligação for feita diretamente ao inversor, não só a bateria fica suscetível a danos, como a tensão de entrada do inversor também flutua, provocando avarias.</p>
<p>3. Sistema de elevada potência com um grande número de painéis solares: por exemplo, um sistema de 15 kW com 30 painéis solares deve ser ligado primeiro a uma caixa combinadora. A caixa combinadora agrega a corrente de vários painéis e também pode detetar falhas de painéis individuais; por exemplo, se um painel estiver bloqueado, a caixa combinadora pode detetá-lo de imediato antes de afetar todo o sistema. Se a ligação for feita diretamente ao inversor, a falha de um único painel pode paralisar todo o sistema, dificultando a resolução do problema.</p>
<p>4. Ambientes extremos: por exemplo, em zonas com temperaturas tão baixas como -20 °C, a tensão de circuito aberto dos painéis solares pode ser cerca de 15% superior à da temperatura ambiente. Uma tensão que anteriormente estava perfeitamente dentro da gama especificada pode exceder o limite superior a baixas temperaturas. Em altitudes mais elevadas, onde o ar é rarefeito e a dissipação de calor é fraca, mesmo que os parâmetros do inversor correspondam, a ligação direta pode facilmente provocar sobreaquecimento. Nestas situações, são necessários reguladores de tensão ou dispositivos de dissipação de calor adicionais; a ligação direta não é recomendada.</p>
<p>Por fim, recomendamos ligar o sistema sob a orientação de um engenheiro profissional para garantir um sistema solar seguro. Se os parâmetros não corresponderem, o controlador e a caixa combinadora que foram omitidos podem acabar por resultar em custos elevados de reparação para substituir o inversor e os painéis. Como fabricante de produtos solares, incluindo inversor, painel solar, controlador solar e bateria, a Xindun dispõe de uma equipa de mais de 30 engenheiros de elite. Após receber o produto, os clientes podem ligar o sistema de acordo com as instruções de instalação fornecidas. Os nossos engenheiros também prestam orientação remota através de vídeos online para ajudar os clientes a concluir de forma eficiente a instalação do sistema solar e a garantir um funcionamento seguro. Escolher cooperar com a Xindun trará um retorno do investimento a longo prazo.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/why-choose-solar-charge-controller-inverter-combination.html",
        "title_en": "Why Choose Solar Charge Controller Inverter Combination?",
        "title_pt": "Porque escolher a combinação de controlador de carga solar e inversor?",
        "seo_title_pt": "Porque escolher a combinação de controlador de carga solar e inversor?",
        "focuskw_pt": "combinação de controlador de carga solar e inversor",
        "description_pt": (
            "A combinação de controlador de carga solar e inversor integra o controlador solar e o inversor "
            "num único equipamento, convertendo a eletricidade de forma eficiente. Reduz os custos de embalagem "
            "e transporte, poupa espaço de instalação e reduz os passos de instalação, fornecendo energia solar "
            "estável e fiável a casas, empresas e zonas remotas."
        ),
        "body_html": """
<p>A indústria solar global está a passar da «expansão em escala» para «melhorias de elevada qualidade». O modelo de combinação de controlador de carga solar e inversor está a ganhar cada vez mais popularidade. Os sistemas solares convencionais instalam o controlador de carga solar e o inversor em separado. As instalações domésticas podem demorar muito tempo com a cablagem e a afinação, e o equipamento é volumoso quando transportado para o exterior. Em contextos industriais e comerciais, os problemas de compatibilidade entre equipamentos de marcas diferentes podem provocar uma queda acentuada da eficiência de carregamento e paragens frequentes. Para poupar espaço de instalação e reduzir procedimentos complexos, os clientes procuram maior integração, custos mais baixos de instalação e manutenção e um desempenho mais estável do sistema. A combinação de controlador de carga solar e inversor, com o seu desenho integrado dois em um, tornou-se o sistema de energia mais popular do mercado.</p>
<h2>O que é a combinação de controlador de carga solar e inversor?</h2>
<p>A combinação de controlador de carga solar e inversor é um sistema solar que integra um controlador de carga solar e um inversor num único equipamento. Os controladores solares atuam como «gestores de energia», acompanhando em tempo real o ponto de máxima potência dos painéis solares em condições variáveis de luz e temperatura. Ajustam dinamicamente a tensão e a corrente de carga para garantir que a eletricidade gerada pelos painéis solares é armazenada nas baterias com a máxima eficiência. Incorporam também vários mecanismos de segurança, incluindo proteção contra sobrecarga, proteção contra sobredescarga, proteção contra polaridade inversa e proteção contra sobretemperatura, para evitar o inchaço da bateria e a degradação da vida útil devido a um carregamento inadequado, salvaguardando na origem a segurança e a eficiência do processo de armazenamento de energia. O inversor, por outro lado, desempenha um papel crucial como «conversor de energia». Como a energia gerada pelos painéis solares e armazenada nas baterias é CC, não pode satisfazer diretamente as necessidades da maioria dos aparelhos elétricos em casas e empresas que dependem de CA. Por isso, o inversor é responsável por converter com precisão a corrente contínua (CC) de saída dos painéis solares e das baterias em corrente alternada (CA) com tensão e forma de onda estáveis, coerentes com a alimentação da rede. Este inversor não só aciona cargas indutivas de elevada potência, como frigoríficos, aparelhos de ar condicionado e motores, como também impede que as flutuações de corrente interfiram com dispositivos como telemóveis, computadores e instrumentos de precisão, garantindo o funcionamento seguro destes aparelhos. Combinar estes dois componentes simplifica a arquitetura do sistema e cria um sistema de energia solar eficiente e estável.</p>
<h2>Porque escolher a combinação de controlador de carga solar e inversor?</h2>
<p>A combinação de controlador de carga solar e inversor não é apenas o resultado dos avanços tecnológicos, mas também uma escolha inevitável impulsionada pela tendência de integração dos sistemas. Resolve na origem os pontos fracos dos sistemas solares convencionais, como instalação complexa, equipamento fragmentado e fraca compatibilidade. Integra as funções centrais de um controlador de carga solar e de um inversor, simplificando a instalação e a cablagem e poupando aos utilizadores tempo e mão de obra significativos. O seu desenho compacto poupa espaço valioso de instalação e aumenta muito a portabilidade do sistema, adequando-se tanto ao uso doméstico como ao exterior. Evita eficazmente problemas de compatibilidade entre equipamentos diferentes e reduz os pontos de falha do sistema, garantindo níveis mais elevados de estabilidade e fiabilidade de funcionamento, otimizando a eficiência da conversão de energia e proporcionando melhores benefícios de geração. Os sistemas tudo em um oferecem normalmente monitorização centralizada e manutenção simplificada, facilitando a gestão e a resolução de problemas e proporcionando aos utilizadores uma solução solar altamente eficiente.</p>
<p>Seguem-se seis combinações recomendadas de controlador de carga solar e inversor:</p>
<h2>Inversor solar híbrido da série HU 10KW 12KW</h2>
<p>{img1}</p>
<p>Tensão da bateria: 48 V CC</p>
<p>Tensão de saída: 200 V/210 V/220 V/240 V CA</p>
<p>Características:</p>
<p>1. A saída de onda senoidal pura garante o funcionamento estável da carga e protege equipamentos sensíveis contra interferências da forma de onda.</p>
<p>2. Suporta entrada em fase dividida ou saída em fase dividida e entrada monofásica ou saída única de norma americana, adaptando-se a vários ambientes de rede e oferecendo uma instalação flexível e conveniente.</p>
<p>3. O desenho de alta frequência proporciona elevada eficiência e baixas perdas em vazio, reduzindo eficazmente o consumo de energia e os custos de funcionamento.</p>
<p>4. Controlador solar MPPT incorporado com tensão máxima de entrada solar de 500 V, melhorando a utilização da energia solar e acelerando o carregamento da bateria.</p>
<p>5. Suporta alimentação híbrida de energia solar e da rede e carregamento da bateria, alcançando um fornecimento estável 24 horas por dia e otimizando o uso de energia.</p>
<p>6. Pode alimentar cargas diretamente sem baterias, reduzindo o investimento inicial do sistema e adequando-se a ambientes com luz solar abundante.</p>
<p>7. Suporta o funcionamento em paralelo de até seis unidades, com expansão flexível monofásica ou trifásica para responder a requisitos de elevada potência.</p>
<p>8. As funções de carga e descarga por horário de utilização aproveitam as tarifas de ponta e fora de ponta para reduzir os custos de eletricidade, alcançando um funcionamento económico e energeticamente eficiente.</p>
<p>9. Suporta a ativação da bateria de lítio e a comunicação BMS para uma gestão inteligente da bateria e uma carga e descarga seguras.</p>
<p>10. Várias funções de comunicação externa facilitam a monitorização remota e a operação e manutenção inteligentes.</p>
<h2>Inversor solar híbrido da série HFP 1KW-12.3KW</h2>
<p>{img2}</p>
<p>Tensão da bateria: 12 V/24 V/48 V CC</p>
<p>Tensão de saída: 220/230/240 V CA</p>
<p>Características:</p>
<p>1. Uma gama de entrada MPPT ultralarga (até 30 Vcc nos modelos de 12 V e 80 Vcc nos modelos de 48 V) garante uma geração eficiente mesmo em condições de luz fraca ou instável.</p>
<p>2. Um desenho de alta frequência proporciona elevada densidade de potência e um tamanho compacto, resultando em elevada eficiência global e numa pegada compacta, adequado a ambientes de instalação reduzidos.</p>
<p>3. Um desenho de armazenamento de energia bidirecional permite que tanto a energia fotovoltaica como a da rede carreguem a bateria, ou que a bateria descarregue para a carga, proporcionando uma utilização flexível e eficiente da energia.</p>
<p>4. Uma função de definição da corrente on-grid controla com precisão a corrente injetada na rede, cumprindo os regulamentos locais da rede e garantindo segurança e fiabilidade.</p>
<p>5. Suporta modos de funcionamento on-grid, off-grid e híbrido, permitindo uma comutação flexível para responder à procura de energia em diferentes cenários.</p>
<p>6. Uma função de definição da prioridade de saída atribui de forma inteligente a sequência de alimentação das cargas, melhorando a segurança do fornecimento a equipamentos críticos.</p>
<p>7. Uma função de definição da prioridade de carga permite uma coordenação eficiente entre a bateria, a carga e a rede, otimizando a gestão de energia.</p>
<p>8. Suporta comunicação BMS da bateria de iões de lítio para uma gestão inteligente da bateria, garantindo um funcionamento seguro e de longa duração. 9. Suporta funcionamento sem bateria, reduzindo o investimento inicial do sistema e adequando-se ao uso diurno com luz solar abundante.</p>
<p>10. Suporta injeção na rede, permitindo que o excedente de energia regresse à rede e maximizando o valor e os lucros da energia.</p>
<h2>Inversor solar híbrido da série HFP-S 3.3KW- 12.3KW</h2>
<p>{img3}</p>
<p>Tensão da bateria: 24 V/48 V CC</p>
<p>Tensão de saída: 220/230/240 V CA</p>
<p>Características:</p>
<p>1. Saídas CA duplas e gestão inteligente da carga permitem alimentar duas cargas em simultâneo, melhorando a eficiência global da distribuição de energia.</p>
<p>2. O desenho de alta frequência proporciona elevada densidade de potência e tamanho compacto, ao mesmo tempo que oferece elevada eficiência global, poupando espaço de instalação e custos de energia.</p>
<p>3. Uma gama de entrada MPPT ultralarga (mínimo de 40 Vcc nos modelos de 24 V e 80 Vcc nos modelos de 48 V) garante uma geração eficiente mesmo em condições de luz solar instável.</p>
<p>4. O armazenamento de energia bidirecional controla de forma flexível o fluxo de energia, permitindo que tanto a energia solar como a da rede carreguem a bateria e alimentem as cargas, maximizando a utilização da energia.</p>
<p>5. As definições multimodo (on-grid, off-grid e híbrido) adaptam o sistema a diferentes cenários, respondendo de forma flexível às necessidades energéticas industriais ou domésticas.</p>
<p>6. As definições de prioridade de saída distribuem as cargas de forma inteligente, garantindo o fornecimento contínuo a equipamentos críticos e melhorando a fiabilidade do sistema.</p>
<p>7. Suporta comunicação BMS da bateria de iões de lítio para monitorização inteligente e gestão de segurança, prolongando a vida útil da bateria.</p>
<p>8. A prioridade de carga ajustável permite uma gestão coordenada das cargas, da bateria e da rede, otimizando a distribuição de energia.</p>
<p>9. Suporta o modo de funcionamento sem bateria, reduzindo os custos de investimento inicial e adequando-se a cenários com luz solar suficiente ou alimentação temporária.</p>
<h2>Inversor solar híbrido da série HFP-C 4.3KW- 12.3KW</h2>
<p>{img4}</p>
<p>Tensão da bateria: 24 V/48 V CC</p>
<p>Tensão de saída: 220/230/240 V CA</p>
<p>Características:</p>
<p>1. Um anel luminoso LED RGB personalizável com oito cores selecionáveis não só indica o estado de funcionamento, como também cria um ambiente, melhorando a experiência do utilizador.</p>
<p>2. Um controlador solar MPPT incorporado maximiza a eficiência da geração solar, melhorando a velocidade de carregamento da bateria e a fiabilidade do sistema.</p>
<p>3. O desenho de saída CA dupla e gestão inteligente da carga distribui a energia de forma flexível, garantindo o funcionamento estável de equipamentos críticos e melhorando a eficiência global do sistema.</p>
<p>4. Um desenho de alta frequência com elevada densidade de potência e tamanho compacto proporciona elevada eficiência global, poupando espaço de instalação e reduzindo o consumo energético de funcionamento.</p>
<p>5. Um desenho de armazenamento de energia bidirecional permite que a energia solar e a da rede carreguem a bateria, ou que a bateria descarregue para a carga, proporcionando uma utilização flexível e eficiente da energia.</p>
<p>6. Suporta comunicação BMS da bateria de lítio para monitorização inteligente e gestão de segurança, prolongando a vida útil da bateria.</p>
<p>7. Suporta vários modos de funcionamento (on-grid, off-grid e híbrido) para uma comutação flexível e para responder a diversas necessidades de energia.</p>
<p>8. Suporta funcionamento sem bateria, reduzindo os custos de investimento inicial e adequando-se a cenários com luz solar abundante ou alimentação temporária.</p>
<p>9. A prioridade de saída configurável dá prioridade à alimentação das cargas críticas, melhorando a segurança e a fiabilidade do sistema.</p>
<p>10. A prioridade de carga é ajustável para alcançar uma coordenação inteligente entre a carga, a bateria e a rede, otimizar a distribuição de energia e reduzir os custos de funcionamento.</p>
<h2>Inversor solar híbrido da série HFP-E 3.3KW- 12.3KW</h2>
<p>{img5}</p>
<p>Tensão da bateria: 24 V/48 V CC</p>
<p>Tensão de saída: 220/230/240 V CA</p>
<p>Características:</p>
<p>1. Um painel de controlo LCD destacável permite uma operação flexível e monitorização remota em vários cenários de instalação.</p>
<p>2. Um desenho de alta frequência melhora a densidade de potência de saída e reduz o tamanho global, sendo ideal para instalações compactas.</p>
<p>3. O controlador MPPT incorporado otimiza a entrada solar, garantindo um carregamento rápido e estável da bateria.</p>
<p>4. A tecnologia de armazenamento de energia bidirecional permite que tanto a rede como a energia solar carreguem a bateria, melhorando a eficiência energética global.</p>
<p>5. Suporta comunicação com o BMS da bateria de iões de lítio para monitorização em tempo real do estado da bateria e gestão de segurança.</p>
<p>6. Suporta funcionamento multimodo (on-grid, off-grid e híbrido), com o sistema a ajustar automaticamente a estratégia de funcionamento de acordo com a procura.</p>
<p>7. Pode funcionar sem bateria, adequando-se a aplicações com luz diurna abundante e reduzindo o investimento inicial.</p>
<h2>Inversor solar híbrido paralelo da série HP PLUS+</h2>
<p>{img6}</p>
<p>Tensão da bateria: 48 V CC</p>
<p>Tensão de saída: 208/220/230/240</p>
<p>Características:</p>
<p>1. O modelo de 5 kW pode ser ligado em paralelo com até 9 unidades, enquanto os modelos de 10 kW e 12 kW podem ser ligados em paralelo com até 6 unidades (monofásico ou trifásico), facilitando a expansão de sistemas de elevada potência.</p>
<p>2. O desenho de alta frequência melhora a eficiência de conversão, reduz o consumo de energia em vazio e diminui os custos de funcionamento a longo prazo.</p>
<p>3. O controlador MPPT incorporado é compatível com entradas solares até 500 V, garantindo uma geração solar eficiente e estável.</p>
<p>4. Suporta alimentação combinada de energia solar e da rede e carregamento da bateria para responder à procura das cargas 24 horas por dia e otimizar o uso de energia.</p>
<p>5. A alimentação direta sem baterias reduz o investimento inicial e é ideal para locais com luz diurna abundante.</p>
<p>6. As funções de carga e descarga por horário otimizam o uso de energia ao aproveitar as tarifas de ponta e fora de ponta, reduzindo os custos de funcionamento.</p>
<p>7. Suporta a ativação da bateria de iões de lítio e é compatível com comunicação BMS para uma gestão inteligente da bateria e proteção de segurança.</p>
<p>8. Várias interfaces de comunicação externa facilitam a monitorização remota e a integração do sistema.</p>
<p>9. A função de injeção de energia permite que o excedente regresse à rede e gere receita.</p>
<p>Os 6 inversores solares híbridos acima adotam todos o desenho de combinação de controlador de carga solar e inversor, com elevada densidade de potência, tamanho reduzido e elevada eficiência global. Podem responder às diversas necessidades de habitações, indústria e comércio, exterior e zonas remotas com baixa cobertura da rede, reduzir os custos de instalação, operação e manutenção e melhorar a fiabilidade do sistema e o rendimento da geração. </p>
<p>A Xindun é um fabricante de inversores que fornece inversores de alta frequência, inversores de baixa frequência, inversores híbridos, inversores off-grid, inversores monofásicos, inversores de fase dividida e inversores trifásicos ao mercado solar global. São amplamente usados em sistemas solares residenciais, comerciais e industriais. O controlador MPPT incorporado pode maximizar a eficiência da entrada solar, ajustar de forma inteligente a estratégia de carga e descarga da bateria e fornecer saída de onda senoidal pura através da etapa do inversor para garantir o funcionamento seguro dos equipamentos de carga, melhorando assim o rendimento global da geração e a utilização da energia, e concretizando verdadeiramente a otimização do custo do ciclo de vida completo, desde o desenho do sistema até à operação e manutenção. A combinação dos dois tornar-se-á a tendência do futuro mercado da energia solar.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/how-does-solar-panel-to-battery-to-inverter-work.html",
        "title_en": "How Does Solar Panel to Battery to Inverter Work?",
        "title_pt": "Como funciona o sistema de painel solar para bateria e inversor?",
        "seo_title_pt": "Como funciona o sistema de painel solar para bateria e inversor?",
        "focuskw_pt": "painel solar para bateria e inversor",
        "description_pt": (
            "Este artigo analisa os princípios de funcionamento do sistema de painel solar para bateria e inversor, "
            "incluindo como os painéis solares geram eletricidade, como a bateria armazena energia e como o inversor "
            "converte CC em CA para fornecer energia contínua e fiável."
        ),
        "body_html": """
<p>Ao escolher um sistema de energia solar, muitos clientes enfrentam frequentemente um dilema comum na escolha do inversor: devem adquiri-lo com bateria? Considerando as necessidades energéticas da maioria das casas e empresas e os seus ambientes off-grid, recomendamos em geral escolher um sistema com bateria. Um sistema de energia solar completo e eficiente exige mais do que apenas o inversor. O painel solar, a bateria e o inversor trabalham em conjunto como um «par de ouro», formando a cadeia completa desde a captação da energia solar até uma saída de energia estável. Ao trabalharem em conjunto, estes três componentes utilizam a energia solar de forma eficiente, evitam o desperdício de energia e também respondem às necessidades de eletricidade nos períodos de pouca luz solar. Quer compreender porque é preferível um sistema baseado em bateria e como este sistema funciona? A Xindun explica abaixo o funcionamento do painel solar, da bateria e do inversor.</p>
<h2>O que é o painel solar?</h2>
<p>O painel solar, também conhecido como painel solar, é um dispositivo que converte diretamente a energia solar em eletricidade. A sua função principal é utilizar o efeito solar dos materiais semicondutores para converter a energia luminosa em eletricidade, fornecendo energia limpa e renovável a vários dispositivos elétricos. O painel solar é constituído principalmente por várias células solares, normalmente feitas de materiais semicondutores como o silício (como o silício monocristalino e o silício policristalino). Os módulos de silício monocristalino oferecem elevada eficiência e longa vida útil, enquanto os módulos de silício policristalino oferecem uma solução mais económica. Estas células solares possuem uma estrutura eletrónica única: quando os fotões da luz solar atingem a superfície da célula, são absorvidos pelo material semicondutor, o que por sua vez estimula os eletrões no interior do material a libertarem-se das suas ligações atómicas, formando eletrões livres. Sob a influência do campo elétrico interno da célula, estes eletrões livres migram numa direção fixa, gerando uma corrente contínua (CC) contínua.</p>
<p>A energia CC gerada pelo painel solar é a «fonte de energia» de todos os elos subsequentes do sistema elétrico. Sem painéis solares a converter a luz solar em eletricidade, as baterias não têm energia para armazenar, os inversores não têm energia para converter e todo o sistema deixaria de funcionar. Por isso, a eficiência de conversão dos painéis solares determina diretamente a capacidade global de geração do sistema. Quanto maior a eficiência de conversão, mais energia CC é gerada nas mesmas condições de luz solar, e a capacidade subsequente de armazenamento das baterias e dos inversores aumenta em conformidade.</p>
<h2>O que é a bateria?</h2>
<p>A bateria desempenha um papel crucial no sistema de energia solar, armazenando e libertando energia elétrica e servindo de ponte energética entre a geração e o consumo. Durante as horas de luz abundante, a energia CC gerada pelos painéis solares não só alimenta a carga, como também armazena o excedente na bateria. Durante os períodos de pouca luz solar, como à noite ou em dias nublados, as baterias libertam esta energia armazenada, que é depois convertida em CA pelo inversor para alimentar a carga, garantindo um fornecimento contínuo de 24 horas. A bateria resolve eficazmente a natureza intermitente da geração solar, assegurando um funcionamento estável mesmo em condições de escuridão. O tipo e a capacidade das baterias são cruciais para diferentes projetos. A bateria de lítio, com a sua elevada densidade energética, longa vida útil e elevada eficiência de descarga, é adequada a sistemas comerciais e industriais. A bateria de chumbo-ácido, com o seu baixo investimento inicial e tecnologia comprovada, é amplamente usada em projetos off-grid. Escolher a bateria certa com base no orçamento e nas necessidades reais permite alcançar um armazenamento de energia eficiente e melhorar a estabilidade do fornecimento.</p>
<h2>O que é o inversor?</h2>
<p>No processo de painel solar para bateria e inversor, o inversor é o elo-chave entre o armazenamento de energia e o consumo. A sua função central é resolver o «desfasamento das formas de energia», convertendo a corrente contínua (CC) armazenada na bateria em corrente alternada (CA) que cumpre as normas de utilização dos dispositivos. É o conversor central que transforma a energia de «armazenamento» em «utilizável».</p>
<p>Os eletrodomésticos e equipamentos industriais da nossa vida quotidiana necessitam todos de corrente alternada (CA), que deve respeitar normas fixas de tensão e frequência. No entanto, a bateria fornece CC de baixa tensão (como 12 V, 24 V ou 48 V) e não pode alimentar diretamente estes dispositivos. O inversor eleva principalmente a CC de baixa tensão de saída da bateria e converte-a em CA de alta tensão. Por exemplo, a CC de saída de uma bateria de 24 V é convertida pelo inversor em CA padrão de 220 V, 50 Hz, que pode ser ligada diretamente ao sistema elétrico doméstico para satisfazer os requisitos de funcionamento normal dos eletrodomésticos, alcançando a transformação crucial de «armazenamento» para «consumo real de energia». O inversor não só converte a CC armazenada na bateria em CA utilizável, como também converte a CC gerada pelo painel solar em CA para as cargas. Escolher o inversor certo determina a eficiência de conversão e a estabilidade da saída do sistema, e também influencia a segurança e a vida útil de todo o sistema.</p>
<h2>Como funciona o sistema de painel solar para bateria e inversor?</h2>
<p>Num sistema de energia solar, o painel solar, a bateria e o inversor são componentes-chave. O seu funcionamento não é um processo simples de transmissão unidirecional; em vez disso, utilizam controlo inteligente para alcançar uma distribuição eficiente de energia e uma gestão dinâmica. O sistema é normalmente usado em conjunto com o controlador solar. Durante o dia, o painel solar converte a luz solar em corrente contínua (CC). O sistema dá prioridade a esta energia para a carga, respondendo às necessidades imediatas de casas, empresas ou equipamentos industriais. Quando a geração excede a procura da carga, o excedente é transferido para as baterias para armazenamento, pronto a ser usado à noite ou em dias nublados. O inversor desempenha um papel crítico no funcionamento global do sistema. Não só converte a CC em corrente alternada (CA), como também ajusta dinamicamente o fluxo de energia com base no estado da carga e da bateria, garantindo um funcionamento estável e eficiente. Quando o painel solar, o controlador de carga solar, a bateria e os inversores trabalham em conjunto, formam um sistema de energia solar completo e inteligente.</p>
<p>Este artigo analisa o processo de passagem dos painéis solares para a bateria e o inversor. Esperamos que isto ajude os utilizadores a compreender melhor os sistemas solares e a tomar decisões informadas sobre a compra de componentes solares. Como fabricante profissional de painéis solares, baterias, inversores, controladores solares e sistemas solares, a Xindun fornece de forma consistente aos clientes produtos e soluções solares de elevada qualidade para responder às necessidades energéticas do mercado solar global.</p>
<h2>Eis os produtos mais vendidos de «painel solar para bateria e inversor»:</h2>
<table border="1" cellspacing="0" style="width: 750px;">
<tbody>
<tr>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>{img1}</p></td>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>Sistema solar híbrido da série HFP 1KW-12.3KW</p><p>O sistema solar HFP adota um desenho de alta frequência, com eficiência de conversão do inversor até 94%, tensão máxima de entrada solar de 500 Vcc e controlador solar MPPT incorporado para melhorar a eficiência de utilização da energia solar.</p></td>
</tr>
<tr>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>{img2}</p></td>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>Sistema trifásico da série HDSX 3.2KW-160KW</p><p>O sistema solar trifásico HDSX tem funções de três entradas e três saídas, suporta carga trifásica 100% desequilibrada, saída de tensão monofásica e trifásica, e é adequado a projetos industriais e comerciais de grande escala.</p></td>
</tr>
<tr>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>{img3}</p></td>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>Sistema de inversor solar da série WF 700W-40KW</p><p>O sistema de inversor solar da série WF adota um desenho de frequência comercial, com eficiência de conversão do inversor superior a 85%. Pode ser definido de forma flexível para dar prioridade à rede ou ao inversor, e o controlador solar MPPT incorporado é opcional para maximizar a geração solar e melhorar a eficiência global do sistema.</p></td>
</tr>
<tr>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>{img4}</p></td>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>Sistema de gerador solar tudo em um da série ESS 500W-7KW</p><p>O sistema de gerador solar tudo em um ESS adota um desenho integrado, reunindo o inversor, o controlador solar PWM/MPPT e a bateria de chumbo-ácido numa só unidade. Não tem procedimentos de instalação complicados, poupa espaço e é fácil de usar.</p></td>
</tr>
<tr>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>{img5}</p></td>
<td style="width: 370px; text-align: justify; vertical-align: middle;"><p>Sistema de gerador solar tudo em um da série ESS-Li 300W-10KW</p><p>O sistema de gerador solar tudo em um ESS-Li integra um inversor, um controlador solar MPPT e uma bateria de lítio num só sistema. Dispõe de várias interfaces de saída plug and play, incluindo USB, porta CC e tomada CA, que podem ser ligadas diretamente às cargas.</p></td>
</tr>
</tbody>
</table>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/how-to-convert-solar-to-220-volts-without-battery.html",
        "title_en": "How to Convert Solar to 220 Volts Without Battery？",
        "title_pt": "Como converter energia solar para 220 volts sem bateria?",
        "seo_title_pt": "Como converter energia solar para 220 volts sem bateria?",
        "focuskw_pt": "solar para 220 volts sem bateria",
        "description_pt": (
            "O inversor solar Xindun converte a energia solar em 220 volts sem baterias, reduzindo os custos "
            "do sistema em 20%-40%. São adequados para utilização durante o dia com luz solar abundante."
        ),
        "body_html": """
<p>A nossa investigação aprofundada do mercado solar revela que cada vez mais clientes escolhem inversores solares que suportam o funcionamento sem bateria. Isto é especialmente verdade em regiões onde a norma de tensão principal é 220 V, como as Filipinas, a Malásia, Myanmar, a Indonésia, a Arábia Saudita, os Emirados Árabes Unidos, a Nigéria, o Quénia e a África do Sul, entre outras. Para a maioria dos utilizadores comerciais, industriais ou domésticos, a bateria representa normalmente 30% a 50% do custo total do sistema, constituindo não só um investimento inicial elevado, como também exigindo substituição e manutenção regulares. Os inversores solares que suportam o funcionamento sem bateria podem converter diretamente a CC gerada pelos painéis solares em CA de 220 V para as cargas, permitindo o «autoconsumo» durante o dia. Isto reduz eficazmente os custos de construção do sistema e evita os riscos de manutenção e de vida útil associados à bateria.</p>
<p>Para utilizadores com redes relativamente estáveis e consumo concentrado durante o dia, a energia solar pode ser usada para operar diretamente cargas-chave como aparelhos de ar condicionado, frigoríficos, bombas de água e equipamento de escritório, sem necessidade de sistemas dispendiosos de armazenamento de energia, resultando numa configuração de sistema solar com menor investimento e retorno mais rápido.</p>
<h2>O inversor solar pode funcionar sem bateria?</h2>
<p>O facto de o inversor poder funcionar corretamente sem bateria depende do seu tipo e da estabilidade da potência de entrada. Os inversores on-grid ligam-se diretamente à rede, convertendo a CC gerada pelos painéis solares em CA para injeção. Não têm armazenamento de energia e dependem da tensão da rede para sincronização. Se a rede falhar, o inversor desliga-se automaticamente. Os inversores off-grid tradicionais necessitam de baterias para um arranque e uma saída estáveis. Caso contrário, as flutuações dos níveis de energia solar podem provocar paragens frequentes. Embora alguns inversores off-grid no mercado possam funcionar diretamente com painéis solares, a falta de um tampão de bateria significa que a potência de saída fica completamente limitada pelas flutuações da entrada fotovoltaica. Se a luz solar diminuir ou for interrompida, como em dias nublados ou à noite, o inversor deixa imediatamente de fornecer energia, resultando numa fraca fiabilidade do sistema. No entanto, os inversores híbridos da Xindun funcionam sem bateria. Dão prioridade à energia solar para as cargas e passam automaticamente para a rede quando a luz solar é insuficiente, garantindo um fornecimento contínuo. Durante o dia, os utilizadores podem converter diretamente a energia solar em CA de 220 volts para as cargas sem bateria. Há aqui uma desvantagem. Se não tiver baterias nem rede, o sistema ajusta a potência de saída com base na entrada solar em tempo real, o que pode causar instabilidade do sistema solar sob carga. Se precisar de converter energia solar para 220 volts sem bateria, recomenda-se em geral alimentar algumas cargas de baixa potência.</p>
<h2>Porque escolher um inversor solar para 220 volts sem bateria?</h2>
<p>Para muitas empresas e famílias, as principais preocupações ao investir num sistema solar são o custo e o retorno. As baterias, como componente do sistema solar, representam normalmente um terço ou até metade do custo total do sistema. Para um sistema doméstico off-grid típico, uma bateria de chumbo-ácido de 100 Ah e 24 V custa cerca de 500-800 RMB. Para energia noturna básica, são normalmente necessárias duas ou três baterias, elevando o custo total das baterias para 1000-2400 RMB. As baterias de lítio de maior duração são mais caras, custando uma única bateria de lítio de 24 volts e 100 Ah cerca de 1500-2000 RMB.</p>
<p>Um inversor solar de 220 volts sem bateria elimina o custo de compra da bateria e oferece uma estrutura mais simples, exigindo apenas dois componentes centrais: painéis solares e um inversor. Isto pode reduzir o investimento total inicial em 20%-40%. Por exemplo, um sistema que alimenta uma carga de 300 W, como iluminação, frigoríficos ou pequenos aparelhos, custaria cerca de 5 000-6 000 RMB (incluindo painéis solares, inversor e duas baterias de chumbo-ácido) com uma solução baseada em bateria. Uma solução sem bateria custa apenas 3 000-4 000 RMB (incluindo painéis solares e um inversor sem bateria). Isto reduz significativamente a barreira de entrada para utilizadores comuns que experimentam a energia solar e é particularmente adequado a famílias com orçamento limitado, entusiastas de atividades ao ar livre ou pequenas empresas.</p>
<p>As baterias nos sistemas de energia solar exigem manutenção e substituição regulares, o que aumenta os custos de funcionamento. Os sistemas sem bateria evitam problemas como a vida útil da bateria, a perda de capacidade e a substituição regular, reduzindo assim os custos a longo prazo e melhorando a fiabilidade.</p>
<p>As baterias podem causar alguma poluição ambiental, mas os inversores solares off-grid sem bateria contribuem para um ecossistema energético mais limpo e sustentável, alinhado com os conceitos globais de desenvolvimento verde e sustentável.</p>
<h2>Para que são adequados os inversores solares sem bateria?</h2>
<p>Os inversores solares híbridos sem bateria podem fornecer energia estável em vários ambientes e são particularmente adequados a zonas remotas com acesso limitado ou inexistente às redes elétricas tradicionais. Nestes locais, os inversores podem converter diretamente a energia solar em CA, fornecendo eletricidade fiável a casas, escritórios ou pequenas cargas industriais sem depender de sistemas dispendiosos de armazenamento em bateria.</p>
<p>Em aplicações agrícolas, os inversores solares off-grid sem bateria fornecem apoio energético sustentável a terrenos agrícolas e pomares remotos. Como a maioria das operações agrícolas ocorre durante o dia, não é necessária energia 24/7. Os inversores sem bateria podem alimentar diretamente estas cargas com energia solar, oferecendo uma solução sustentável e económica para explorações remotas.</p>
<p>Os inversores off-grid sem bateria também oferecem vantagens únicas em cenários de socorro em catástrofes ou de realojamento temporário. Podem ser implantados rapidamente para fornecer energia imediata aos esforços de salvamento, apoiar equipamentos críticos e ajudar as comunidades a restabelecer rapidamente as funções básicas após cortes de energia ou catástrofes.</p>
<p>{img1}</p>
<p>A seguir, recomendamos cinco inversores solares Xindun que podem converter energia solar diretamente para 220 volts:</p>
<table border="1" cellspacing="0" style="width: 750px;">
<tbody>
<tr>
<td style="width: 284px; text-align: justify; vertical-align: middle;"><p>{img2}</p></td>
<td style="width: 456px; text-align: justify; vertical-align: middle;"><p>Inversor solar HP PLUS+ sem bateria 5KW/10KW/12KW</p><p>CC 48 volts para CA 220 volts</p><p>Suporta funcionamento em paralelo. O modelo de 5 kW pode ligar até 9 unidades em paralelo, 45 kW; os de 10 kW/12 kW podem ligar até 6 unidades em paralelo, 60 kW/72 kW; e os de 10 kW/12 kW suportam definições de carga e descarga por horário para aproveitar as tarifas de ponta e de vazio e poupar custos de eletricidade.</p></td>
</tr>
<tr>
<td style="width: 284px; text-align: justify; vertical-align: middle;"><p>{img3}</p></td>
<td style="width: 456px; text-align: justify; vertical-align: middle;"><p>Inversor solar HFP sem bateria 1KW-12.3KW</p><p>CC 12/24/48 volts para CA 220 volts</p><p>Suporta definições flexíveis dos modos de funcionamento off-grid, ligado à rede, híbrido e sem bateria, controlador solar MPPT incorporado e tensão máxima de entrada solar até 500 Vcc.</p></td>
</tr>
<tr>
<td style="width: 284px; text-align: justify; vertical-align: middle;"><p>{img4}</p></td>
<td style="width: 456px; text-align: justify; vertical-align: middle;"><p>Inversor solar HFP-S sem bateria 3.3KW-12.3KW</p><p>CC 24/48 volts para CA 220 volts</p><p>O desenho de saída CA dupla garante que a tensão, a fase e a frequência das duas saídas CA são completamente coerentes. É adequado para alimentar duas cargas em simultâneo, evitando perdas de energia e anomalias do equipamento causadas pela diferença de fase, e melhorando a estabilidade e a fiabilidade do sistema.</p></td>
</tr>
<tr>
<td style="width: 284px; text-align: justify; vertical-align: middle;"><p>{img5}</p></td>
<td style="width: 456px; text-align: justify; vertical-align: middle;"><p>Inversor solar HFP-C sem bateria 4.3KW-12/3KW</p><p>CC 24/48 volts para CA 220 volts</p><p>Adota um desenho elegante de faixa luminosa em anel RGB para apresentar de forma intuitiva o estado de funcionamento; equipado com função de saída CA dupla, pode alimentar várias cargas em simultâneo, suportar aplicações em vários cenários e melhorar a compatibilidade do sistema e a eficiência de funcionamento.</p></td>
</tr>
<tr>
<td style="width: 284px; text-align: justify; vertical-align: middle;"><p>{img6}</p></td>
<td style="width: 456px; text-align: justify; vertical-align: middle;"><p>Inversor solar HFP-E sem bateria 3.3KW-12.3KW</p><p>CC 24/48 volts para CA 220 volts</p><p>Suporta um desenho de painel LCD destacável de controlo remoto, o que facilita a instalação e a operação remota em diferentes cenários.</p></td>
</tr>
</tbody>
</table>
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
