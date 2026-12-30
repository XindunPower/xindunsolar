#!/usr/bin/env python3
"""Portuguese reader-facing copy for xindun-power news page 6.

Listing: https://www.xindun-power.com/news/6.html
The WordPress title is already the page H1; do not prepend an 18pt title in the body.
Featured images stay out of the body. Extra images use {img1}, {img2}, ...
"""

from __future__ import annotations

import re

ARTICLES = [
    {
        "source_url": "https://www.xindun-power.com/industry-news/what-you-should-know-about-hybrid-inverter-before-building-solar-system.html",
        "title_en": "What You Should Know About Hybrid Inverter Before Building Solar System？",
        "title_pt": "O que deve saber sobre o inversor híbrido antes de construir o sistema solar?",
        "seo_title_pt": "O que deve saber sobre o inversor híbrido antes de construir o sistema solar?",
        "focuskw_pt": "inversor híbrido",
        "description_pt": (
            "O artigo explica como o inversor híbrido converte de forma eficiente a energia CC gerada pelos painéis solares "
            "em energia CA que a carga pode receber, e como escolher o inversor híbrido certo para construir um sistema solar estável."
        ),
        "body_html": """
<p>Em muitos países, os cortes de energia, o fornecimento pouco fiável e as contas de eletricidade cada vez mais elevadas tornaram-se comuns. Em regiões como as Filipinas, o Irão e o Iraque, os cortes de energia ocorrem mais de uma dezena de vezes por ano; é frequente as famílias estarem a preparar o jantar e a energia falhar de súbito, e as lojas perderem receita devido às interrupções. Neste contexto, cada vez mais famílias instalam um sistema de energia solar na esperança de obter uma fonte de eletricidade mais estável e controlável.</p>
<p>Nos últimos anos, com a maturidade da tecnologia solar e a descida dos custos, a taxa de adoção do inversor híbrido continuou a disparar. É possível vê-los tanto em projetos solares residenciais em telhado como em sistemas solares comerciais de pequena escala. Cada vez mais utilizadores percebem que escolher o inversor híbrido certo é um pré-requisito fundamental para maximizar o valor do sistema solar. A seguir, vamos guiá-lo na compreensão do inversor híbrido, para o ajudar a preparar-se plenamente antes de construir o seu sistema solar.</p>
<h2>O que é o inversor híbrido?</h2>
<p>O inversor híbrido é o «cérebro» e o «coração» do sistema de energia solar. A sua missão central é converter, de forma eficiente, segura e estável, a corrente contínua (CC) gerada pelos painéis solares na corrente alternada (CA) habitualmente usada nas nossas casas. Forma normalmente o sistema solar com os painéis solares, a bateria e um controlador solar MPPT. Durante o dia, depois de os painéis solares gerarem eletricidade, o inversor dá prioridade ao uso da energia solar para alimentar as cargas domésticas; qualquer excedente é armazenado automaticamente nas baterias. Em dias nublados ou à noite, quando a geração solar é insuficiente, o inversor passa automaticamente para a energia da bateria; quando a bateria está fraca, volta a comutar para a rede. Toda a comutação de modo é concluída em milissegundos, sem necessidade de operação manual.</p>
<p>Ao mesmo tempo, o inversor está equipado com um controlador solar MPPT, que pode ajustar em tempo real o estado de funcionamento dos painéis solares de acordo com a intensidade da luz solar, melhorando assim a eficiência de geração em 15%–25% e garantindo a estabilidade e a segurança do inversor, da bateria e dos aparelhos durante o funcionamento a longo prazo.</p>
<h2>Porque é que o inversor híbrido é o núcleo do sistema solar?</h2>
<p>Num sistema solar completo, o inversor híbrido desempenha um papel central. Sem o inversor, a eletricidade gerada pelos painéis solares não pode ser usada pelos aparelhos domésticos. O desempenho, a estabilidade e a capacidade de gestão do inversor afetam diretamente a eficiência de geração, a segurança e a experiência de utilização de todo o sistema.</p>
<p>O inversor solar é o núcleo sobretudo porque desempenha a função fundamental de «conversão de energia». Os painéis solares só conseguem gerar corrente contínua (CC), enquanto os aparelhos domésticos e comerciais dependem de corrente alternada (CA). Se a eficiência de conversão do inversor for baixa, mesmo com muitos painéis solares, a receita da geração não pode ser plenamente aproveitada. Por exemplo, um sistema de 5 kW que use um inversor com 94% de eficiência de conversão pode gerar mais 300-500 kWh de eletricidade por ano do que um que use um inversor com 85% de eficiência, o que afeta diretamente a receita da geração e o período de retorno do investimento.</p>
<p>O inversor híbrido é o «centro de despacho de energia» de todo o sistema. Gere de forma inteligente a relação entre a energia solar, a bateria e a rede, decidindo quando usar a energia solar, quando carregar as baterias, quando descarregar as baterias e até quando voltar a comutar para a rede. Esta comutação automática ao nível do milissegundo garante um fornecimento estável aos utilizadores mesmo com alterações da luz solar, cobertura de nuvens ou cortes súbitos de energia. Sem um inversor inteligente, o fornecimento contínuo e as estratégias de poupança e armazenamento de energia são impossíveis.</p>
<p>O inversor atua também como «gestor de segurança» do sistema solar. Monitoriza em tempo real a tensão, a corrente, a temperatura e a carga do sistema. Em caso de riscos como sobrecarga, curto-circuito, sobreaquecimento ou entrada fotovoltaica anómala, o inversor toma rapidamente ações de proteção, como desligar a saída, reduzir a potência ou alertar o utilizador, evitando assim danos na bateria, sobreaquecimento da cablagem ou até riscos de incêndio. Todos os inversores híbridos Xindun estão equipados com funções de proteção abrangentes para garantir um funcionamento seguro durante a utilização.</p>
<h2>Como escolher o inversor híbrido certo?</h2>
<p>Escolher o inversor certo determina se o seu sistema consegue funcionar de forma estável e sustentável a longo prazo. O inversor híbrido tem de conseguir alimentar a carga real e trabalhar eficazmente com a bateria, os painéis solares e a rede. Por isso, não pode olhar apenas para a «potência de saída»; tem também de considerar o cenário de consumo, o tipo de carga, os hábitos de utilização e o orçamento. A Xindun Power, enquanto fabricante de inversores híbridos, dispõe de uma equipa de investigação e desenvolvimento com mais de 30 profissionais de elite, capaz de fornecer soluções completas adaptadas às suas necessidades concretas de energia e ao ambiente. Além disso, todos os nossos inversores híbridos passaram certificações internacionais de terceiros, como CE, TUV, CCC e RoHS, o que nos torna um parceiro fiável. A seguir, recomendamos oito inversores híbridos mais vendidos no mercado para o ajudar a fazer a escolha certa:</p>
<h2>Inversor híbrido da série HFP 1KW-12.3KW</h2>
<p>{img1}</p>
<p>Tensão da bateria: CC 12 V/24 V/48 V</p>
<p>Saída: CA 220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Suporta vários modos de funcionamento: on-grid, off-grid e híbrido.</p>
<p>2. O desenho de armazenamento de energia bidirecional permite o fluxo de energia nos dois sentidos; tanto a energia solar como a da rede podem carregar a bateria.</p>
<p>3. Utiliza uma estrutura de alta frequência, o que resulta em elevada densidade de potência, menor dimensão e maior eficiência global de funcionamento.</p>
<p>4. Ampla gama de tensão MPPT: 30 V-500 V.</p>
<p>5. Suporta o modo de funcionamento sem bateria, permitindo o uso normal mesmo sem bateria.</p>
<p>6. Equipado com função de comunicação BMS da bateria de lítio, permitindo a ligação inteligente às baterias de lítio e a monitorização em tempo real do estado da bateria.</p>
<p>7. Suporta a definição da prioridade de saída e da prioridade de carga, que podem ser ajustadas de forma flexível de acordo com as necessidades.</p>
<h2>Inversor híbrido da série HU 10KW-12KW</h2>
<p>{img2}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA: L1-N-L2 (L1-L2: 200/210/220/240 Volt; L1-N/L2-N: 100/105/110/120 Volt)</p>
<p>Características:</p>
<p>1. Suporta carga e descarga por horário de utilização, permitindo definir de forma flexível os períodos com base nas tarifas de ponta e fora de ponta para reduzir o custo global da eletricidade;</p>
<p>2. Suporta entrada e saída em fase dividida, ou entrada e saída monofásicas de norma americana, adaptando-se a diferentes normas da rede;</p>
<p>3. Suporta até 6 unidades a funcionar em paralelo, com funcionamento paralelo monofásico ou trifásico, expandindo facilmente a capacidade do sistema;</p>
<p>4. Suporta o modo de funcionamento sem bateria (unidade única), fornecendo energia à carga mesmo sem bateria;</p>
<p>5. Suporta o fornecimento híbrido de energia solar e da rede, podendo carregar a bateria em simultâneo e melhorar a eficiência energética;</p>
<p>6. Dispõe de função de ativação da bateria de lítio e suporta a comunicação BMS da bateria de lítio, para uma gestão mais segura e inteligente;</p>
<p>7. Controlador solar MPPT incorporado, com tensão de entrada FV até 500 V, adaptando-se a cadeias FV mais longas;</p>
<p>8. Suporta vários métodos de comunicação externos para monitorização inteligente ou gestão remota.</p>
<h2>Inversor híbrido paralelo da série HP PLUS+ 10KW-12KW</h2>
<p>{img3}</p>
<p>Saída: CA 200 V/208 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Suporta até 6 unidades a funcionar em paralelo, permitindo o funcionamento paralelo monofásico ou trifásico para responder a diferentes necessidades de potência.</p>
<p>2. Suporta definições de carga/descarga por horário de utilização, permitindo programar de forma flexível o funcionamento da bateria com base nas tarifas de ponta e fora de ponta, reduzindo ainda mais os custos de eletricidade.</p>
<p>3. Controlador solar MPPT incorporado; suporta tensão de entrada FV até 500 V.</p>
<p>4. Suporta tanto a energia solar como a da rede para alimentar a carga, carregando ambas a bateria para uma utilização híbrida da energia.</p>
<p>5. Suporta o modo de funcionamento sem bateria (funcionamento não paralelo), permitindo alimentar a carga com energia solar mesmo sem bateria.</p>
<p>6. Dispõe de ativação da bateria de lítio e de comunicação com o BMS da bateria de lítio, para uma gestão mais segura e inteligente da bateria.</p>
<p>7. Dispõe de função de injeção na rede, permitindo devolver o excedente de energia à rede e melhorar a utilização global do sistema.</p>
<h2>Inversor híbrido de fase dividida da série LU 3KW-12KW</h2>
<p>{img4}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA 200 V/208 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Suporta entrada e saída em fase dividida, com funções de entrada em fase dividida e monofásica livremente configuráveis;</p>
<p>2. Apresenta um desenho exterior totalmente novo, com controlador solar MPPT incorporado opcional;</p>
<p>3. Adota um desenho de baixa frequência para maior eficiência do inversor e saída de onda senoidal pura de elevada qualidade;</p>
<p>4. A corrente de carga da rede é ajustável, permitindo uma configuração mais flexível da capacidade da bateria;</p>
<p>5. Suporta vários modos de funcionamento, comutáveis livremente de acordo com diferentes cenários;</p>
<p>6. Suporta a comunicação BMS da bateria de lítio para gestão da bateria em tempo real;</p>
<p>7. Compatível com geradores a diesel ou a gasolina, garantindo um funcionamento estável mesmo em ambientes com más condições de energia;</p>
<p>8. Desenho de montagem na parede, de instalação simples e conveniente, que poupa espaço.</p>
<h2>Inversor híbrido trifásico da série HDSX 3.2KW-160KW</h2>
<p>{img5}</p>
<p>Tensão da bateria: CC 48 V/96 V/192 V/384 V</p>
<p>Saída: CA 380 V/400 V</p>
<p>Características:</p>
<p>1. Capaz de lidar com cargas trifásicas 100% desequilibradas, com capacidade de arranque de pico três vezes superior e saída de onda senoidal pura, adequado a grandes projetos industriais e comerciais;</p>
<p>2. Desenho de entrada de baixa tensão da bateria, compatível com vários tipos de bateria, e suporte da funcionalidade de três entradas e três saídas;</p>
<p>3. Gama ajustável da corrente de carga da rede de 0~45 A, permitindo uma configuração mais flexível da bateria;</p>
<p>4. Controlador solar PWM ou MPPT incorporado opcional, para responder às necessidades de diferentes sistemas solares;</p>
<p>5. Gama ultralarga de rejeição de perturbações da tensão de entrada, garantindo um funcionamento estável mesmo em ambientes com má qualidade da rede ou grandes flutuações;</p>
<p>6. Suporta várias interfaces de comunicação, permitindo a ligação a RS485 e a aplicação móvel (WIFI/GPRS) para monitorização remota;</p>
<h2>Inversor híbrido da série LF 1KW-12KW</h2>
<p>{img6}</p>
<p>Tensão da bateria: CC 12 V/24 V/48 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. A corrente de carga da rede é ajustável na gama de 0–30 A, e estão disponíveis vários modos de funcionamento.</p>
<p>2. Uma nova função de consulta de códigos de avaria permite aos utilizadores verificar facilmente o estado do equipamento e resolver problemas.</p>
<p>3. A potência de pico de arranque pode atingir mais de três vezes a potência nominal, com um sistema de proteção totalmente automático para garantir um funcionamento estável e seguro a longo prazo.</p>
<p>4. Utilizando um desenho de frequência de rede, produz uma onda senoidal pura com elevada eficiência de conversão do inversor.</p>
<p>5. Adequado a aplicações industriais e civis, apresenta uma estrutura de montagem na parede para instalação fácil.</p>
<p>6. Compatível com geradores a diesel ou a gasolina, pode funcionar de forma fiável mesmo em ambientes com más condições de energia.</p>
<h2>Gerador solar tudo-em-um da série ESS 500W-7KW</h2>
<p>{img7}</p>
<p>Tensão da bateria: CC 12 V/24 V/48 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Oferece várias portas de saída, incluindo saída CA, CC 12 V e CC 5 V, para responder às necessidades de diferentes dispositivos;</p>
<p>2. Desenho integrado, que combina o inversor, o controlador solar PWM/MPPT e a bateria de chumbo-ácido num único sistema;</p>
<p>3. Possui três vezes a potência de pico, proporcionando maior capacidade de arranque da carga;</p>
<p>4. Suporta três modos de funcionamento ajustáveis: prioridade CA, modo de poupança de energia ECO e prioridade FV;</p>
<p>5. O regulador de tensão AVR incorporado garante uma saída contínua e estável de tensão em onda senoidal pura;</p>
<p>6. Equipado com função de visualização de códigos de avaria, para monitorização fácil e em tempo real do estado de funcionamento do equipamento;</p>
<h2>Gerador solar tudo-em-um da série ESS-Li 300W-10KW</h2>
<p>{img8}</p>
<p>Tensão da bateria: CC 12,8 V/25,6 V/51,2 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Desenho compacto e esteticamente agradável, equipado com várias interfaces de saída convenientes: USB, porta CC e tomada CA;</p>
<p>2. Integra o controlador solar MPPT, o inversor e a bateria de lítio numa só unidade, para instalação fácil;</p>
<p>3. Suporta monitorização por WiFi ou aplicação móvel, para consulta conveniente do estado de funcionamento;</p>
<p>4. Dispõe de várias proteções contra sobretensão, sobretemperatura e sobrecarga, e pode comunicar com o BMS da bateria para um funcionamento mais seguro e estável;</p>
<p>5. Métodos de carga flexíveis, permitindo carregar através de energia solar, geradores a diesel/gasolina ou rede CA;</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/how-does-inverter-with-24-hours-backup-keep-your-power-always-on.html",
        "title_en": "How Does Inverter with 24 Hours Backup Keep Your Power Always On?",
        "title_pt": "Como é que o inversor com backup de 24 horas mantém a sua energia sempre ligada?",
        "seo_title_pt": "Como é que o inversor com backup de 24 horas mantém a sua energia sempre ligada?",
        "focuskw_pt": "inversor com backup de 24 horas",
        "description_pt": (
            "O inversor de backup de 24 horas é um sistema de energia que integra tecnologia de inversor, armazenamento de energia, "
            "gestão da bateria e alimentação de emergência, fornecendo energia ininterrupta à carga durante 24 horas em cortes de energia."
        ),
        "body_html": """
<p>Quer se trate de uma falha da rede elétrica em grande escala causada por condições ambientais severas, de um corte de energia de curta duração devido à instabilidade da rede, ou de medidas de racionamento desencadeadas por uma carga excessiva da rede regional, os cortes de energia estão a tornar-se mais frequentes e imprevisíveis. Quando ocorrem cortes, os aparelhos domésticos desligam-se, as luzes apagam-se, os alimentos estragam-se e as empresas sofrem perda de dados, interrupções de produção e de serviço, o que resulta em grande inconveniente, perdas económicas e até riscos de segurança. Os inversores de armazenamento de energia de 24 horas, capazes de fornecer energia 24 horas por dia, estão a tornar-se gradualmente a fonte de alimentação preferida de casas e empresas. Não só respondem a necessidades de energia de curto prazo, como também fornecem energia ininterrupta durante 24 horas. Então, porque é que cada vez mais pessoas escolhem o inversor da Xindun Power como backup de 24 horas? Como é que os inversores conseguem um fornecimento ininterrupto de 24 horas?</p>
<h2>O que é o inversor de backup de 24 horas?</h2>
<p>O inversor de backup de 24 horas é um sistema de backup de energia que integra tecnologia de inversor, armazenamento de energia, gestão da bateria e alimentação de emergência. Este sistema é composto por painéis solares, inversor, bateria (como baterias de fosfato de ferro-lítio/baterias de chumbo-ácido) e controlador solar. A função principal do inversor é converter a corrente contínua (CC) gerada pelos painéis solares ou a energia CC armazenada nas baterias em corrente alternada (CA) utilizável pela carga. Mesmo em caso de corte total da rede, consegue continuar a alimentar a carga até 24 horas ou mesmo mais, através do armazenamento de energia da bateria.</p>
<p>Quando a rede está normal, carrega automaticamente a bateria; em caso de corte de energia, o sistema passa automaticamente para a alimentação pela bateria em menos de 10 ms, garantindo o funcionamento estável de equipamentos críticos como frigoríficos, televisões, iluminação e computadores, e evitando interrupções, desconexões ou danos.</p>
<p>Ao contrário dos sistemas UPS tradicionais, a autonomia do inversor de backup de 24 horas deixa de estar limitada a dezenas de minutos ou a algumas horas, e alcança um verdadeiro «fornecimento de energia a todas as horas» através de baterias de armazenamento de maior capacidade e de tecnologia de inversor de elevada eficiência.</p>
<h2>Como é que o inversor consegue um fornecimento de 24 horas?</h2>
<p>A chave para o inversor conseguir fornecer energia durante 24 horas reside na gestão inteligente da energia e na colaboração eficiente com o sistema de armazenamento. O inversor de backup de 24 horas dispõe normalmente de um banco de baterias de elevada capacidade. Nos períodos de sol abundante, a corrente contínua (CC) gerada pelos painéis solares é convertida em corrente alternada (CA) pelo inversor. Dá-se prioridade ao uso da energia FV para satisfazer a procura da carga, enquanto qualquer excedente é armazenado no banco de baterias como energia de reserva através do BMS. Neste processo, o controlador solar MPPT do inversor desempenha um papel crucial, maximizando a eficiência de geração FV em 10%-30%.</p>
<p>A possibilidade de alcançar um verdadeiro «fornecimento de 24 horas» depende de a capacidade da bateria ser suficiente para corresponder à carga real. Por exemplo, uma carga doméstica típica situa-se entre cerca de 1 kWh e 2 kWh/hora, exigindo pelo menos 24 kWh de bateria de armazenamento para fornecer energia durante todo o dia. Se a carga incluir equipamentos de elevada potência, como aparelhos de ar condicionado, frigoríficos ou servidores, a capacidade da bateria tem de ser ainda maior. Quanto mais abundante for a capacidade da bateria, mais tempo o sistema consegue manter o fornecimento e melhor consegue enfrentar ambientes extremos, como chuva contínua ou cortes de energia prolongados.</p>
<p>Quando a luz solar é insuficiente, o sistema comuta automaticamente o fornecimento de energia: primeiro passa para o armazenamento da bateria. Se a capacidade da bateria descer abaixo de um limiar predefinido, comuta de forma contínua para a rede, carregando a bateria em simultâneo. Em zonas remotas sem cobertura da rede, o sistema pode também ser combinado com um gerador a diesel para formar um modo complementar FV-armazenamento-diesel. Quando a energia FV e o armazenamento são insuficientes, o gerador arranca automaticamente para complementar a energia, garantindo um fornecimento contínuo de 24 horas em ambientes off-grid.</p>
<h2>Porque escolher o inversor de backup de 24 horas?</h2>
<p>O inversor de backup de 24 horas está a atrair cada vez mais a atenção de famílias e empresas em zonas com escassez de energia, redes instáveis, custos elevados de eletricidade e zonas remotas sem eletricidade. Fornece um fornecimento contínuo e estável aos equipamentos críticos, alcançando verdadeiros «cortes de energia impercetíveis». Em comparação com os sistemas UPS tradicionais ou os geradores a diesel, oferece maior autonomia, custos de funcionamento mais baixos e maior segurança, permitindo ainda integrar a energia solar para reduzir as despesas diárias de eletricidade. Nas casas, os inversores podem gerar eletricidade para garantir o funcionamento contínuo, 24 horas por dia, de equipamentos essenciais como frigoríficos, ventiladores e routers, evitando que os alimentos se estraguem ou que o trabalho seja interrompido. Os utilizadores industriais e comerciais incluem pequenas e médias empresas de fabrico, centros de dados, lojas de conveniência e hospitais. Para a indústria transformadora, um corte súbito de energia pode provocar a paragem da linha de produção, e o backup de 24 horas pode evitar perdas de centenas de milhares. As unidades de cuidados intensivos hospitalares e os servidores de centros de dados exigem energia absolutamente contínua, e este inversor pode garantir o funcionamento ininterrupto dos servidores, reduzindo a ocorrência de acidentes médicos. Estações de base em zonas remotas, alojamentos em ilhas, locais de operação no terreno e cenários de emergência em catástrofes, como centrais solares no deserto e ranchos remotos, podem alcançar autossuficiência no fornecimento de energia e libertar-se da dependência da rede, combinando «FV + inversor de armazenamento de 24 horas».</p>
<p>O inversor solar off-grid da Xindun Power pode servir como energia de backup, fornecendo energia ininterrupta 24/7. Trabalha normalmente em conjunto com a bateria de armazenamento para garantir o fornecimento com a energia de reserva armazenada durante o dia, mesmo na ausência de luz solar. A nossa gama de inversores off-grid vai de 300 W a 160 kW, respondendo às necessidades de energia de vários locais. Quer se trate de backup de emergência ou de implementação a longo prazo num sistema de energia solar, a Xindun Power pode fornecer produtos de inversor de elevada eficiência adaptados aos requisitos concretos do seu projeto.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/why-is-48-volt-off-grid-inverter-the-best-choice-for-your-solar-system.html",
        "title_en": "Why Is 48 Volt Off Grid Inverter the Best Choice for Your Solar System?",
        "title_pt": "Porque é que o inversor off-grid de 48 volts é a melhor escolha para o seu sistema solar?",
        "seo_title_pt": "Porque é que o inversor off-grid de 48 volts é a melhor escolha para o seu sistema solar?",
        "focuskw_pt": "inversor off-grid de 48 volts",
        "description_pt": (
            "O inversor off-grid de 48 volts usa um banco de baterias CC de 48 volts como entrada e funciona de forma independente "
            "em ambiente off-grid, sem depender da rede pública, produzindo energia CA para alimentar a carga."
        ),
        "body_html": """
<p>Impulsionada por fatores como a escassez global de energia, o envelhecimento das redes elétricas e a infraestrutura insuficiente em zonas remotas, a procura de sistemas de alimentação independentes está em constante aumento. Ao construir um sistema solar off-grid eficiente e fiável, a seleção dos componentes centrais é crucial, sendo o inversor solar off-grid um componente central que afeta o funcionamento global do sistema. No mercado existem inversores de diferentes níveis de tensão, como 12 Volt, 24 Volt e 48 Volt. Então, porque é que o inversor off-grid de 48 Volt é muitas vezes considerado a melhor escolha para o seu sistema solar?</p>
<h2>O que é o inversor off-grid de 48 Volt?</h2>
<p>Um inversor off-grid de 48 Volt é um dispositivo inversor capaz de funcionar de forma independente, sem a participação da rede pública. Usa um banco de baterias de 48 Volt como fonte de energia, convertendo a corrente contínua (CC) armazenada em corrente alternada (CA) utilizável pelos aparelhos domésticos, garantindo um fornecimento independente mesmo em caso de corte total da rede, rede fraca ou falha prolongada. É normalmente usado em conjunto com a bateria: o excedente de energia CC gerado durante o dia é armazenado na bateria. Quando a luz solar é insuficiente ou à noite, a energia CC da bateria é convertida de novo em CA pelo inversor, garantindo o fornecimento contínuo à carga. É independente da rede elétrica externa, proporciona uma geração estável, tem baixos custos de manutenção e longa vida útil. Ao contrário do inversor on-grid, o inversor off-grid costuma ter um controlador de carga solar incorporado ou integrado, que gere a carga e a descarga da bateria, garantindo um fornecimento estável mesmo quando a rede está desligada.</p>
<p>Num sistema de energia solar, uma tensão mais elevada significa que é necessária menos corrente para entregar a mesma potência. Por exemplo, um sistema com uma carga de cerca de 2400 W pode exigir quase 200 A de corrente para funcionar com um banco de baterias de 12 Volt, enquanto um sistema de 48 Volt só consome cerca de 50 A. Esta diferença não só afeta a eficiência, como também questões práticas como o aquecimento das linhas, os riscos de segurança e a vida útil do inversor. Os sistemas de 48 Volt são mais adequados a projetos solares de média e grande escala, como os usados em contextos residenciais, agrícolas ou comerciais, para manter a estabilidade a longo prazo.</p>
<h2>Porque é que o inversor off-grid de 48 Volt é adequado ao sistema de energia solar?</h2>
<p>Os inversores off-grid de 48 Volt oferecem maior eficiência, melhor estabilidade e menor custo global. Devido ao seu nível de tensão mais elevado, os inversores off-grid de 48 Volt sofrem menos perdas de energia durante a conversão de CC para CA. Em comparação com o inversor de 12 Volt, os modelos de 48 Volt oferecem normalmente uma melhoria de 5%-10% na eficiência de conversão. Por exemplo, num sistema solar de 10 kW que gera 12 000 kWh por ano, o inversor de 48 Volt pode converter mais 600-1200 kWh por ano, o que resulta numa receita adicional de 600-1200 yuan por ano a um preço residencial de 1 yuan/kWh. Ao mesmo tempo, a corrente mais baixa reduz as perdas de calor dos componentes internos do inversor, prolongando a vida útil do equipamento e reforçando ainda mais a rentabilidade a longo prazo do sistema.</p>
<p>Os sistemas de 48 V também apresentam menor flutuação de tensão, adaptando-se melhor a diferentes tipos de carga e evitando danos no equipamento devido à instabilidade da tensão. Ao acionar equipamentos de elevada potência, como aparelhos de ar condicionado e bombas de água, a sua estabilidade supera largamente a dos modelos de tensão mais baixa.</p>
<p>Embora o preço unitário do inversor off-grid de 48 Volt possa ser ligeiramente superior ao dos modelos de 12 Volt ou 24 Volt, o sistema de 48 Volt oferece melhor relação qualidade-preço em termos de custo global do sistema. Em primeiro lugar, o sistema de 48 Volt consome menos corrente, exigindo fios mais finos e reduzindo os custos de cablagem em mais de 30%. Em segundo lugar, num sistema de baterias de chumbo-ácido, para um banco de baterias da mesma capacidade, o sistema de 48 V precisa apenas de metade do número de baterias do sistema de 24 V e de um quarto das do sistema de 12 V, reduzindo assim os custos de aquisição das baterias e o espaço de instalação. Num sistema de baterias de lítio, a bateria é na maior parte dos casos um desenho integrado de 48 V, exigindo normalmente apenas uma bateria para corresponder diretamente ao inversor off-grid de 48 V, com vantagens em potência de saída, estabilidade e escalabilidade.</p>
<h2>Em que cenários é adequado o inversor off-grid de 48 Volt?</h2>
<p>Os inversores off-grid de 48 Volt são amplamente usados em aplicações residenciais, comerciais e de emergência ao ar livre, e oferecem forte adaptabilidade de potência. As zonas rurais e remotas, ou as famílias que desejam desligar-se da rede, podem escolher o inversor off-grid de 48 Volt para satisfazer as necessidades diárias de energia e garantir um fornecimento contínuo de dia e de noite, mesmo em dias nublados ou chuvosos. As aplicações industriais e comerciais podem escolher o inversor off-grid de 48 Volt como fonte principal ou de backup para reduzir os custos de funcionamento. Muitos clientes também instalam inversores off-grid de 48 Volt para enfrentar cortes súbitos de energia ou reduzir as contas de eletricidade. É um produto inversor que vale a pena investir a longo prazo.</p>
<p>A Xindun Power, enquanto fabricante de inversores off-grid, tem mais de 20 anos de experiência na investigação, desenvolvimento, produção e venda de inversores solares. Podemos fornecer inversores off-grid com diferentes tensões: 12 Volt, 24 Volt, 48 Volt, 96 Volt, 192 Volt e 384 Volt, respondendo facilmente às necessidades de diferentes sistemas solares.</p>
<p>Este é um inversor off-grid Xindun que suporta saída de 48 Volt. Consulte a imagem para mais detalhes:</p>
<div style="overflow: auto;"><table border="1" cellspacing="0" style="width: 750px;">
<tbody>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img1}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor off-grid de 48 Volt da série HU 10KW-12KW</p>
<p>Suporta definições flexíveis de entrada e saída em fase dividida, ou de entrada e saída monofásicas de norma americana, para responder às normas de tensão de diferentes regiões.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img2}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor off-grid paralelo de 48 Volt da série HP PLUS+ 10KW-12KW</p>
<p>Dispõe de função de funcionamento em paralelo e pode suportar até 6 unidades em paralelo (funcionamento paralelo monofásico/trifásico), com potência total de 60KW/72KW.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img3}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor off-grid de 48 Volt da série HFP</p>
<p>5KW 6.3KW 8.3KW 10.3KW 12.3KW</p>
<p>Suporta definições flexíveis de três modos de funcionamento: off-grid, on-grid e híbrido. Tem controlador solar MPPT incorporado e tensão máxima de entrada FV de 500 V.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img4}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor híbrido off-grid de 48 Volt da série HFP-E</p>
<p>5KW, 6.3KW, 8.3KW, 10.3KW, 12.3KW. O desenho do painel de controlo remoto LCD destacável adapta-se a diferentes ambientes de instalação; dispõe também de dupla saída CA, permitindo alimentar em simultâneo dois tipos de carga.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img5}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor off-grid trifásico de 48 Volt da série HDSX</p>
<p>3.2KW 4.8KW 5.6KW 6.4KW 8KW 10KW 12KW</p>
<p>Dispõe de três entradas e três saídas, e consegue lidar com cargas trifásicas 100% desequilibradas, sendo adequado a cargas de elevada potência.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img6}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor off-grid de fase dividida de 48 Volt da série LU</p>
<p>3KW 5KW 6KW 8KW 10KW 12KW</p>
<p>Suporta funções de entrada e saída em fase dividida, bem como definições de saída em fase dividida e entrada monofásica, podendo corresponder de forma flexível às normas da rede de diferentes regiões.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img7}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Inversor off-grid de 48 Volt da série WF</p>
<p>1.5KW 2KW 3KW 3.5 KW 4KW 5KW 6KW 7KW 8KW 10KW</p>
<p>Concebido para funcionamento em baixa frequência, a corrente de carga da rede é ajustável de 0-20 A, e podem ser definidos dois modos de funcionamento: prioridade da rede e prioridade do inversor.</p>
</td>
</tr>
<tr>
<td style="width: 472px; text-align: justify;"><p>{img8}</p></td>
<td style="width: 472px; vertical-align: middle;">
<p>Gerador solar off-grid de 48 Volt da série ESS</p>
<p>5KW 6KW 7KW</p>
<p>Adota um desenho tudo-em-um, que integra o inversor, a bateria de chumbo-ácido e o controlador solar MPPT numa só unidade. É fácil de instalar e pode ser usado simplesmente ligando-o à carga.</p>
</td>
</tr>
</tbody>
</table></div>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/what-can-8kw-solar-hybrid-inverter-do.html",
        "title_en": "What Can 8KW Solar Hybrid Inverter Do?",
        "title_pt": "O que pode fazer o inversor solar híbrido de 8 kW?",
        "seo_title_pt": "O que pode fazer o inversor solar híbrido de 8 kW?",
        "focuskw_pt": "inversor solar híbrido de 8 kw",
        "description_pt": (
            "O inversor solar híbrido de 8 kW é um inversor de potência média com saída nominal de 8 kW, "
            "capaz de satisfazer as necessidades diárias de energia de casas, lojas e pequenas fábricas."
        ),
        "body_html": """
<p>Muitos clientes enfrentam um dilema ao comprar um inversor solar híbrido: escolher um inversor solar de potência demasiado baixa arrisca sobrecarregar a casa ou a fábrica, fazendo-o falhar em momentos críticos; escolher um inversor solar de potência demasiado elevada parece um desperdício, com custos iniciais elevados e possíveis perdas de energia no funcionamento diário. Então, como escolher a potência certa do inversor solar híbrido? De acordo com o feedback dos distribuidores, muitos clientes optam pelo inversor solar híbrido de 8 kW para o fornecimento de energia de casas e pequenas empresas. Isto satisfaz as necessidades diárias básicas de eletricidade e pode suportar as necessidades básicas de energia de pequenos escritórios ou lojas. Em comparação com inversores solares híbridos de menor potência, o inversor solar híbrido de 8 kW mantém um funcionamento estável mesmo sob cargas de pico, reduzindo o risco de cortes de energia; em comparação com inversores solares híbridos de maior potência, o investimento inicial e os custos de funcionamento são mais razoáveis, tornando-o mais rentável.</p>
<h2>Que cargas pode alimentar o inversor solar híbrido de 8 kW?</h2>
<p>O inversor solar híbrido de 8 kW tem uma potência de saída nominal de 8 kW, situando-se na gama de potência média e sendo adequado a casas, lojas e pequenas fábricas. Pode alimentar várias cargas, como aparelhos domésticos, 1 aparelho de ar condicionado de 3,5 kW, 1 aparelho de ar condicionado de 1,5 kW, 1 frigorífico de 300 W, 1 máquina de lavar de 1 kW, 1 placa de indução (ou micro-ondas) de 1 kW e cerca de 700 W de equipamento de iluminação, mantendo eficazmente a carga total de pico em torno de 8 kW. O inversor consegue produzir energia de forma estável, garantindo o funcionamento normal dos aparelhos, ao mesmo tempo que aproveita plenamente a eficiência da geração solar e da bateria de armazenamento, reduzindo a dependência da rede e o desperdício de energia.</p>
<p>Se a potência total da carga ultrapassar 8 kW, o inversor entra em estado de sobrecarga. Uma ligeira sobrecarga de curta duração pode acionar mecanismos de proteção, como o ajuste automático da saída ou a prioridade às cargas críticas, mas uma sobrecarga sustentada faz o inversor desligar-se automaticamente para evitar o sobreaquecimento ou danos nos componentes eletrónicos internos. Isto não só interrompe o fornecimento, como também pode encurtar a vida útil do inversor solar híbrido e da bateria. No desenho do sistema e na utilização diária, é crucial estimar com precisão a carga elétrica total e reservar redundância suficiente para garantir que o inversor funciona sempre numa gama segura e eficiente. Se não tiver a certeza de como calcular isto, pode contactar a equipa da Xindun Power para obter ajuda na compra do inversor solar híbrido adequado.</p>
<p>Seguem-se 8 inversores solares híbridos de 8 kW populares da Xindun Power:</p>
<h2>Inversor solar híbrido de 8 kW da série HFP</h2>
<p>{img1}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA 220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Modos de funcionamento flexíveis: suporta os modos off-grid, on-grid e híbrido, permitindo aos utilizadores configurar livremente as definições de acordo com as necessidades.</p>
<p>2. Funcionamento sem bateria: pode gerar energia com energia solar mesmo sem bateria.</p>
<p>3. Compacto e eficiente: utiliza tecnologia de alta frequência, o que resulta em dimensão compacta, elevada eficiência de conversão, desenho que poupa espaço e menor consumo de energia.</p>
<p>4. Armazenamento de energia bidirecional: a energia solar e a da rede podem carregar a bateria, garantindo um fornecimento flexível e fiável.</p>
<p>5. Comunicação BMS: suporta a comunicação com o sistema BMS da bateria de lítio, otimizando o desempenho e a vida útil da bateria.</p>
<p>6. Prioridade ajustável: permite definir as prioridades de saída e de carga para uma gestão fina do consumo de energia e das fontes de armazenamento.</p>
<p>7. MPPT ultralargo: dispõe de uma gama extremamente ampla de tensão de entrada solar (mínimo 80 Vcc), maximizando a eficiência de geração solar.</p>
<p>8. Suporta injeção na rede: o excedente de energia solar pode ser devolvido em segurança à rede.</p>
<h2>Inversor solar híbrido de 8 kW da série HFP-C</h2>
<p>{img2}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA 220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Gestão inteligente da carga: o desenho de dupla saída CA alimenta em simultâneo dois tipos de carga, otimizando a eficiência energética.</p>
<p>2. Ecrã elegante: a luz LED em anel RGB personalizável oferece 8 cores, combinando estética com indicação de estado.</p>
<p>3. Desenho de elevada eficiência: utiliza um desenho de alta frequência, elevada densidade de potência, dimensão compacta e elevada eficiência global.</p>
<p>4. Modos de funcionamento flexíveis: suporta os modos off-grid, híbrido e on-grid, permitindo aos utilizadores personalizar as definições de acordo com as necessidades.</p>
<p>5. Definições de prioridade: as prioridades de saída e de carga personalizáveis garantem o fornecimento às cargas críticas.</p>
<p>6. Armazenamento de energia bidirecional: suporta carga e descarga bidirecionais tanto da energia solar como da rede, permitindo uma gestão flexível da energia.</p>
<p>7. Gama MPPT ultralarga: controlador solar MPPT incorporado com tensão máxima de entrada solar de 500 V.</p>
<p>8. Funcionamento sem bateria: suporta o modo sem bateria, reduzindo os custos do sistema.</p>
<p>9. Gestão da bateria de lítio: equipado com função de comunicação BMS para monitorização em tempo real do estado da bateria, prolongando a vida útil da bateria.</p>
<h2>Inversor solar híbrido trifásico de 8 kW da série HDSX</h2>
<p>{img3}</p>
<p>Tensão da bateria: CC 48 V/96 V/192 V</p>
<p>Saída: CA 380 V/400 V</p>
<p>Características:</p>
<p>1. Elevada capacidade de carga: consegue suportar cargas trifásicas 100% desequilibradas, suporta uma potência de pico três vezes superior e fornece energia estável em onda senoidal pura.</p>
<p>2. Modos de entrada/saída: suporta entrada de baixa tensão da bateria, função de três entradas e três saídas, e é compatível com saída monofásica e trifásica.</p>
<p>3. Compatibilidade do controlador solar: controlador solar PWM ou MPPT incorporado opcional, para uma gestão flexível da carga solar.</p>
<p>4. Carga da rede ajustável: a corrente de carga da rede é ajustável de 0 a 45 A, para responder às necessidades de diferentes sistemas.</p>
<p>5. Várias interfaces de comunicação: suporta várias interfaces de comunicação opcionais para monitorização remota do funcionamento do sistema, incluindo RS485 e monitorização por aplicação móvel (WIFI/GPRS).</p>
<p>6. Ampla adaptabilidade de tensão: possui imunidade ultralarga à tensão de entrada, consegue adaptar-se a ambientes de rede adversos e garante o funcionamento estável do sistema.</p>
<h2>Inversor solar híbrido de fase dividida de 8 kW da série LU</h2>
<p>{img4}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA N-L1: 80 VCA-133 VCA (105 VCA)/85 VCA-138 VCA (110 VCA)</p>
<p>90 VCA-143 VCA (115 VCA)/95 VCA-148 VCA (120 VCA)</p>
<p>L1-N-L2</p>
<p>105 VCA: (L1-L2: 160 VCA~266 VCA, L1-N/L2-N: 80 VCA~133 VCA)</p>
<p>110 VCA: (L1-L2: 170 VCA~276 VCA, L1-N/L2-N: 85 VCA~138 VCA)</p>
<p>115 VCA: (L1-L2: 180 VCA~286 VCA, L1-N/L2-N: 90 VCA~143 VCA)</p>
<p>120 VCA: (L1-L2: 190 VCA~296 VCA, L1-N/L2-N: 95 VCA~148 VCA)</p>
<p>Características:</p>
<p>1. Métodos de entrada/saída: suporta entrada e saída em fase dividida, bem como saída em fase dividida e entrada monofásica, respondendo às necessidades de diferentes ambientes de energia.</p>
<p>2. Desenho de aspeto inovador: aspeto elegante, com controlador solar MPPT incorporado opcional.</p>
<p>3. Carga da rede ajustável: a corrente de carga da rede pode ser definida de forma flexível de acordo com a capacidade da bateria do utilizador, adaptando-se a diferentes necessidades de armazenamento.</p>
<p>4. Elevada eficiência e baixas perdas: emprega um transformador de frequência de rede de baixas perdas, o que resulta em elevada eficiência do inversor e potência de saída em onda senoidal pura.</p>
<p>5. Compatibilidade com bateria de lítio: dispõe de função de comunicação BMS da bateria de lítio, permitindo a monitorização em tempo real do estado da bateria e prolongando a vida útil da bateria.</p>
<p>6. Instalação fácil: desenho de montagem na parede, que poupa espaço e facilita a instalação.</p>
<p>7. Vários métodos de geração: compatível com geradores a diesel ou a gasolina, adequado a redes instáveis ou ambientes de energia adversos.</p>
<h2>Inversor solar híbrido de 8 kW da série WF</h2>
<p>{img5}</p>
<p>Tensão da bateria: CC 48 V/96 V/192 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Carga CA ajustável: gama de corrente de carga CA de 0~20 A, permitindo configurar de forma flexível a capacidade da bateria de acordo com as necessidades do utilizador.</p>
<p>2. MPPT incorporado: controlador solar MPPT incorporado opcional, para uma carga solar eficiente.</p>
<p>3. Definições multimodo: suporta os modos de prioridade CA ou prioridade do inversor, para responder a diferentes estratégias de consumo.</p>
<p>4. Comunicação remota: suporta interface RS485 e monitorização por aplicação móvel (opcional), para gestão e manutenção remotas convenientes.</p>
<p>5. Função de monitorização de avarias: função acrescentada de consulta de códigos de avaria, para monitorização conveniente e em tempo real do estado de funcionamento do equipamento.</p>
<p>6. Modo de geração: compatível com geradores a diesel ou a gasolina, adaptável a vários ambientes de energia adversos.</p>
<h2>Inversor solar híbrido de 8 kW da série WD</h2>
<p>{img6}</p>
<p>Tensão da bateria: CC 48 V/96 V/192 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Corrente de carga ajustável: gama de corrente de carga da rede de 0~20 A, ajustável de forma flexível de acordo com diferentes capacidades de bateria.</p>
<p>2. Vários modos de funcionamento: oferece três modos de funcionamento: prioridade da rede, prioridade do inversor e modo de poupança de energia, que podem ser definidos livremente de acordo com os cenários reais de utilização, melhorando a flexibilidade energética.</p>
<p>3. Saída de onda senoidal pura: adota um desenho de transformador toroidal de baixas perdas, garantindo elevada eficiência do inversor e produzindo energia em onda senoidal pura, para um funcionamento mais estável dos aparelhos elétricos.</p>
<p>4. Forte compatibilidade: suporta entrada de gerador a diesel/gasolina, permitindo o funcionamento em ambientes instáveis e adversos.</p>
<p>5. Monitorização de códigos de avaria: função acrescentada de consulta de códigos de avaria, permitindo aos utilizadores monitorizar em tempo real o estado de funcionamento do sistema e facilitando a resolução de problemas e a manutenção.</p>
<p>6. MPPT opcional: controlador solar MPPT incorporado opcional, para maior eficiência de carga solar e melhor desempenho global de geração do sistema.</p>
<p>7. Métodos de comunicação: suporta interface de comunicação RS485 e monitorização remota por aplicação móvel (opcional), facilitando a gestão remota e a consulta de dados.</p>
<h2>Inversor solar híbrido de 8 kW da série LF</h2>
<p>{img7}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Forte capacidade de arranque: ostenta mais de 3 vezes a potência de pico de arranque e está equipado com vários mecanismos de proteção automática.</p>
<p>2. Cenários aplicáveis: apresenta desenho de montagem na parede para instalação fácil, adequado tanto a ambientes industriais como residenciais.</p>
<p>3. Forma de onda de saída: equipado com um transformador toroidal de baixas perdas, produz energia em onda senoidal pura, adequada a vários aparelhos elétricos de precisão.</p>
<p>4. Corrente de carga e modos de funcionamento: a corrente de carga da rede é ajustável na gama de 0–30 A e suporta vários modos de funcionamento, permitindo uma configuração otimizada para diferentes necessidades de energia.</p>
<p>5. Monitorização em tempo real de códigos de avaria: inclui uma função de consulta de códigos de avaria, permitindo aos utilizadores compreender a qualquer momento o estado de funcionamento do equipamento e melhorando a eficiência da manutenção.</p>
<h2>Inversor solar híbrido de 8 kW da série DF</h2>
<p>{img8}</p>
<p>Tensão da bateria: CC 48 V</p>
<p>Saída: CA 110 V/120 V/220 V/230 V/240 V</p>
<p>Características:</p>
<p>1. Ecrã duplo: dispõe de ecrãs LCD interno e externo, com um interruptor de alimentação de um só botão no painel externo, para uma operação simples e intuitiva.</p>
<p>2. Cenários de aplicação: adequado a vários ambientes, incluindo iates, autocaravanas, ambulâncias, caravanas e fornecimento de energia doméstico.</p>
<p>3. Processador: emprega um microprocessador dedicado para melhorar a velocidade de processamento de instruções e garantir o funcionamento fluido do sistema.</p>
<p>4. Modos de funcionamento flexíveis: suporta tanto o modo de prioridade da alimentação CA como o de prioridade do inversor, para se adaptar a diferentes necessidades de utilização.</p>
<p>5. Controlador solar MPPT: controlador solar MPPT incorporado opcional, para melhorar a eficiência da carga solar.</p>
<p>6. Ajuste flexível da corrente: gama de corrente de carga CA de 0–30 A, livremente combinável com a capacidade da bateria.</p>
<p>7. Consulta de avarias: equipado com função de consulta de códigos de avaria, ajuda os utilizadores a determinar rapidamente o estado do equipamento.</p>
<h2>Aplicações do inversor solar híbrido de 8 kW</h2>
<p>O inversor solar híbrido de 8 kW da Xindun Power foi aplicado com sucesso em casas, lojas, pequenas fábricas, supermercados, etc., acumulando rica experiência em casos bem-sucedidos. Quer se trate de acionar aparelhos domésticos como aparelhos de ar condicionado e frigoríficos, de garantir o funcionamento diário de pequenas empresas, ou de fornecer energia independente em zonas remotas sem cobertura da rede, consegue proporcionar um fornecimento estável. Durante o processo de instalação e implementação, se os clientes não tiverem a certeza de como calcular a potência total da carga, não conseguirem determinar se a capacidade da bateria é adequada, ou se preocuparem se o inversor consegue funcionar de forma estável em ambientes adversos, a nossa equipa ajudará os clientes a instalar e a afinar corretamente o sistema do inversor até este funcionar de forma estável. Isto ajudou milhares de utilizadores a alcançar a autossuficiência energética e a reduzir os custos de eletricidade.</p>
<p>{img9}</p>
<h2>Porque escolher a Xindun Power como fornecedor de inversores solares híbridos?</h2>
<p>A Xindun Power é um fabricante de inversores solares híbridos com mais de 20 anos de experiência na indústria solar. Os nossos produtos são vendidos em mais de 100 países em todo o mundo, e possuímos conhecimentos técnicos maduros e vasta experiência de aplicação. Os nossos inversores solares híbridos oferecem uma ampla gama de potência, de 300 W a 160 kW, para responder às necessidades de vários sistemas de energia. Prestamos apoio técnico personalizado e serviços de personalização OEM, podendo personalizar o aspeto do inversor, o logótipo, as configurações de parâmetros e as soluções de sistema para os nossos clientes. Com um sistema rigoroso de controlo de qualidade, uma rede abrangente de serviço pós-venda e numerosos estudos de caso de projetos bem-sucedidos, o nosso inversor solar híbrido de 8 kW tornou-se um parceiro de longo prazo de muitos distribuidores e grossistas em todo o mundo.</p>
""".strip(),
    },
    {
        "source_url": "https://www.xindun-power.com/faq/does-the-solar-inverter-turn-off-at-night.html",
        "title_en": "Does the Solar Inverter Turn Off at Night?",
        "title_pt": "O inversor solar desliga-se à noite?",
        "seo_title_pt": "O inversor solar desliga-se à noite?",
        "focuskw_pt": "o inversor solar desliga-se à noite",
        "description_pt": (
            "Este artigo explica se o inversor solar se desliga à noite, porque é que o inversor entra automaticamente "
            "em espera ou se desliga à noite devido à tensão solar insuficiente, e como obter um fornecimento estável à noite."
        ),
        "body_html": """
<p>A geração de energia solar está a ser ativamente promovida em todo o mundo, e os sistemas solares estão a entrar gradualmente nas casas, tornando-se um pilar crucial do fornecimento de eletricidade doméstico. Da geração doméstica às grandes centrais solares, a tecnologia solar está a transformar a nossa estrutura elétrica. Como componente central do sistema solar, o inversor solar converte a corrente contínua (CC) gerada pelos painéis solares na corrente alternada (CA) exigida pela carga. Muitos clientes que instalaram sistemas solares têm dúvidas sobre o funcionamento noturno do inversor solar: o inversor solar desliga-se automaticamente à noite, quando não há luz solar? Hoje, a Xindun Power vai abordar o funcionamento noturno do inversor solar.</p>
<h2>Porque é que o inversor solar se desliga automaticamente à noite?</h2>
<p>O arranque e o funcionamento do inversor solar dependem da energia em corrente contínua (CC) fornecida pelos painéis solares. Durante o dia, quando a luz solar incide, os painéis absorvem a energia solar e convertem-na em energia CC. Quando a tensão CC atinge o limiar de arranque do inversor, este arranca automaticamente, convertendo a energia CC em corrente alternada (CA) para uso doméstico.</p>
<p>À noite, os painéis solares deixam de receber luz solar e já não conseguem gerar energia CC suficiente, fazendo a tensão descer rapidamente abaixo do limiar de arranque. O inversor solar deteta esta alteração através do módulo de deteção de tensão. Para evitar o consumo desnecessário de energia e garantir a segurança do equipamento, entra automaticamente em espera ou desliga-se. Este mecanismo automático de arranque e paragem é um mecanismo de proteção do inversor solar, prolongando a vida útil do equipamento e reduzindo o consumo noturno desnecessário de energia. Por isso, é normal que o inversor solar se desligue automaticamente à noite.</p>
<h2>O inversor solar consegue fornecer energia normalmente à noite?</h2>
<p>Se o inversor solar se desliga automaticamente à noite, quando não há luz solar, isso significa que não consegue alimentar a carga de todo? Não. Quando os utilizadores veem o inversor solar entrar em modo de «repouso» ou «espera» à noite, isso não significa que o sistema deixa de fornecer energia; significa antes que o componente solar pausa o funcionamento. Os inversores solares off-grid e os inversores híbridos equipados com bateria podem passar normalmente para a alimentação da carga pela bateria à noite. Os inversores solares off-grid com bateria não só satisfazem as necessidades de eletricidade doméstica durante o dia, como também armazenam o excedente de energia na bateria. Quando não há luz solar à noite, embora o inversor solar deixe de fornecer energia através da energia solar, o inversor solar da Xindun Power pode passar automaticamente para o modo de alimentação pela bateria em 4 milissegundos, permitindo que cargas domésticas como iluminação, frigoríficos, câmaras de vigilância e candeeiros de rua continuem a funcionar de forma estável. Para utilizadores em zonas remotas ou com redes instáveis, usar um inversor solar off-grid com baterias proporciona um fornecimento estável à noite.</p>
<p>Os inversores híbridos oferecem opções mais flexíveis de fornecimento noturno. Podem comutar de forma inteligente entre energia solar, energia da bateria e energia da rede, de acordo com o consumo real de eletricidade. Por exemplo, em países com tarifas de eletricidade de ponta e vale, os utilizadores podem configurar o uso noturno da energia da rede, de preço mais baixo, para carregar a bateria, dando prioridade à energia solar durante o dia e reduzindo o custo de retirar energia da rede nas horas de ponta. Mesmo que os painéis solares deixem de funcionar, o inversor híbrido pode ainda selecionar a fonte de energia mais económica, da bateria ou da rede, para continuar a alimentar a casa, garantindo um fornecimento ininterrupto à noite. Em cenários que exigem energia 24 horas, como casas, escolas, escritórios, hospitais e hotéis, o inversor solar híbrido e o inversor solar off-grid são a chave para alcançar um fornecimento noturno independente.</p>
<h2>Como reduzir as perdas do inversor solar à noite?</h2>
<p>Como alcançar «armazenamento eficiente de energia durante o dia e fornecimento inteligente à noite»? Para melhor aproveitar a geração solar, é crucial gerir de forma racional a carga e a descarga do inversor solar à noite. Os inversores solares com capacidade de carga e descarga por horário de utilização são muito populares no mercado. Podem pré-definir os horários de carga e descarga com base nos hábitos de consumo doméstico e nas flutuações do preço da rede (se existirem tarifas de ponta e fora de ponta), alcançando uma distribuição inteligente da energia. Por exemplo, em países com políticas de tarifas de ponta e fora de ponta, como as Filipinas, a África do Sul, o Brasil e a Nigéria, o preço da eletricidade à noite é mais baixo e o preço diurno é mais elevado. Os utilizadores podem reduzir os custos diários de eletricidade programando de forma inteligente o modo de funcionamento do inversor.</p>
<p>As séries HU e HP PLUS+ 10KW/12KW da Xindun Power são inversores solares híbridos com definições de carga e descarga por horário de utilização. Os utilizadores podem configurar a bateria para carregar a partir da rede à noite e dar prioridade à energia da bateria durante as tarifas diurnas de ponta, com base nas tarifas locais da rede. Em alternativa, podem programar a descarga em horários noturnos específicos para evitar o desperdício de eletricidade e prolongar a vida útil da bateria. Por exemplo, em zonas com tarifas de ponta e vale, o sistema pode ser definido para passar automaticamente para a compensação pela rede entre as 23:00 e as 7:00 do dia seguinte (horas fora de ponta), para carregar totalmente a bateria ao preço mais baixo possível, evitando o uso da eletricidade cara da rede durante o dia. Ao mesmo tempo, o sistema pode ser predefinido para passar automaticamente para a energia da bateria nas horas noturnas de ponta (por exemplo, das 19:00 às 22:00), para garantir o funcionamento estável de cargas de elevada potência, como aparelhos de ar condicionado e eletrodomésticos de cozinha, evitando eficazmente os prémios de preço da rede nas horas de ponta e ajudando os utilizadores a poupar nos custos de eletricidade.</p>
<p>Seguem-se informações detalhadas sobre os inversores solares das séries HU e HP PLUS+:</p>
<h2>Inversor solar de fase dividida da série HU 10KW/12KW</h2>
<p>{img1}</p>
<p>O inversor solar da série HU fornece CC 48 V para CA 100/105/110/120 Vca, L1-N-L2 (L1-L2: 200/210/220/240 Vca; L1-N/L2-N: 100/105/110/120 Vca). É um inversor solar híbrido com desenho de alta frequência, saída de onda senoidal pura, e suporta entrada e saída em fase dividida ou entrada e saída monofásicas de norma americana, adequado a países com saída de dupla tensão. Suporta uma combinação de energia solar e CA para alimentar a carga e carregar a bateria, e dispõe de capacidade de carga e descarga por horário de utilização. Os utilizadores podem configurar o inversor para usar diferentes estratégias de carga e descarga em diferentes momentos do dia, com base nas condições da carga noturna, o que resulta numa saída mais estável da bateria à noite e reduz o risco de encurtar a vida útil da bateria devido a um funcionamento prolongado com carga elevada. Podem funcionar até seis unidades em paralelo, em monofásico ou trifásico, permitindo expandir facilmente o sistema. Equipado com controlador solar MPPT incorporado e tensão máxima de entrada solar de 500 V, permite uma colocação mais flexível dos painéis solares e maior eficiência de geração. É compatível com a comunicação BMS da bateria de lítio e com funções de ativação da bateria, prolongando a vida útil da bateria. Quando funciona como unidade autónoma, pode alimentar a carga com energia solar sem bateria, adequado a aplicações com baixos custos de investimento inicial.</p>
<h2>Inversor solar paralelo da série HP PLUS+ 10KW/12KW</h2>
<p>{img2}</p>
<p>O inversor solar HP PLUS+ fornece CC 48 V para CA 200 V/208 V/220 V/230 V/240 V. É um inversor solar híbrido paralelo que pode suportar até seis unidades a funcionar em paralelo, com potência total de 60KW/72KW, respondendo às necessidades do sistema de energia em diferentes fases e tornando-se a escolha preferida para aplicações industriais e comerciais. Dispõe também de definições personalizáveis de carga e descarga por horário de utilização, permitindo otimizar de forma flexível o funcionamento com base nas tarifas de ponta e fora de ponta ou nos hábitos de utilização. A carga pode ser feita à noite, quando os preços da eletricidade são mais baixos, e a energia solar pode ser usada para gerar eletricidade para as casas durante o dia, criando o modelo de distribuição de energia mais económico. Dispõe de função de ativação da bateria de lítio e pode alcançar uma gestão mais refinada da bateria através da comunicação BMS, melhorando de forma abrangente a segurança, a durabilidade e a inteligência do sistema. Ostenta uma tensão de saída solar ultralarga de 500 Vcc e controlador solar MPPT incorporado, maximizando o uso eficiente da energia solar.</p>
<p>Para mais informações sobre o inversor solar, contacte a equipa da Xindun Power.</p>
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
