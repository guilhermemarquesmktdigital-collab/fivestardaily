import json
EMAIL = "contact@fivestardaily.com"
UPD = "2026-11-13"

S = {
 'rs_preload': ['Rockstar Support: Grand Theft Auto VI Pre-Load FAQ', 'https://support.rockstargames.com/articles/7nPqOA2uCbpEQHXx7KVrYd'],
 'ps_preload': ['PlayStation Blog: Pre-load Grand Theft Auto VI on PS5 starting today', 'https://blog.playstation.com/?p=425567'],
 'ps_features': ['PlayStation Blog: Grand Theft Auto VI plays best on PS5 November 19', 'https://blog.playstation.com/2026/06/24/grand-theft-auto-vi-plays-best-on-ps5-november-19/'],
 'wc_cloud': ['Windows Central: GTA 6 will be playable on Xbox Cloud Gaming, with a few catches', 'https://www.windowscentral.com/gaming/xbox/grand-theft-auto-6-will-be-playable-on-xbox-cloud-gaming-but-there-are-a-few-catches'],
 'wc_samsung_tv': ["Windows Central: 'GTA 6' is live with Xbox Cloud Gaming on Samsung TVs, no console required", 'https://www.windowscentral.com/gaming/xbox/gta-6-is-live-with-xbox-cloud-gaming-on-samsung-tvs-no-console-required'],
 'nbc_samsung_tv': ['Notebookcheck: GTA 6 now playable on Samsung Smart TVs, no console required', 'https://www.notebookcheck.net/GTA-6-now-playable-on-Samsung-Smart-TVs-no-Sony-PS5-or-Xbox-console-required.1472002.0.html'],
 'push_code': ['Push Square: GTA 6 physical edition is a code in the box', 'https://www.pushsquare.com/news/2026/06/gta-6-physical-edition-doesnt-come-with-discs-its-a-code-in-the-box'],
 'wikily': ['Wikily: GTA 6 trailers', 'https://wikily.gg/gta-6/trailers'],
 'gtaintel_t': ['GTAintel: GTA 6 Trailer 1 vs Trailer 2', 'https://gtaintel.com/news/gta-6-trailer-1-vs-trailer-2-differences'],
 'gfinity': ['Gfinity: Every confirmed location in Leonida', 'https://www.gfinityesports.com/article/gta-6-map-guide-every-confirmed-location-in-leonida'],
}

GUIDES = [
 {'slug': 'release-date', 'cat': 'start', 'mins': 3, 'upd': '2026-12-09', 'src': ['ps_preload', 'wc_cloud', 'wc_samsung_tv', 'nbc_samsung_tv', 'rs_preload'],
  'title': {'en': 'GTA 6 release date: out now (Nov 19, 2026), editions and platforms', 'es': 'Fecha de GTA 6: ya salió (19 nov 2026), ediciones y plataformas', 'pt': 'Data de GTA 6: já saiu (19 nov 2026), edições e plataformas'},
  'lede': {'en': 'GTA 6 released November 19, 2026 on PS5 and Xbox Series X|S. Unlock time, editions, file size (about 212 GB on PS5, 234 GB on Xbox) and what is confirmed.',
           'es': 'GTA 6 salió el 19 de noviembre de 2026 en PS5 y Xbox Series X|S. Fecha, plataformas, tamaño y lo confirmado.',
           'pt': 'GTA 6 saiu em 19 de novembro de 2026 no PS5 e Xbox Series X|S. Data, plataformas, tamanho e o que é confirmado.'},
  'body': {
   'en': """<p><strong>Quick answer:</strong> GTA 6 launched on November 19, 2026. On PS5 it unlocked at midnight in your own time zone, so for most people that is the night of November 18 going into the 19th. Free space needed: about 212 GB on PS5 and 234 GB on Xbox Series X|S.</p>
<h2>The date</h2><p>Grand Theft Auto VI launches on <strong>Thursday, November 19, 2026</strong>.</p>
<h2>Platforms</h2><ul><li><strong>PlayStation 5</strong> and <strong>PS5 Pro</strong></li><li><strong>Xbox Series X|S</strong></li><li><strong>Xbox One and Xbox Series X|S through Xbox Cloud Gaming</strong>, from launch day</li></ul>
<p>Cloud play on Xbox runs at Xbox Series S settings. At launch it did not cover TVs, but since December 8, 2026 the game also streams to supported Samsung Smart TVs (models released after 2021) through the Xbox app in Samsung Gaming Hub, with a digital copy bought through Xbox and a Bluetooth controller. PC and mobile are still not included, and Rockstar has not announced a PC version.</p>
<h2>What time it unlocks</h2><p>On PS5 the game unlocks at <strong>midnight local time</strong> in each country. New Zealand goes first, and the rest of the world follows as midnight reaches each time zone. If you are on Xbox, check the store page on your console for your local unlock time.</p>
<h2>Our tip</h2><p>Pre-load now, so launch night is only about the unlock and not a 200 GB download. Our pre-load guide shows how.</p>""",
   'es': """<p><strong>Respuesta rápida:</strong> GTA 6 sale el 19 de noviembre de 2026. En PS5 se desbloquea a la medianoche de tu propia zona horaria, así que para la mayoría es la noche del 18 hacia el 19. Espacio libre necesario: unos 212 GB en PS5 y 234 GB en Xbox Series X|S.</p>
<h2>La fecha</h2><p>Grand Theft Auto VI sale el <strong>jueves 19 de noviembre de 2026</strong>.</p>
<h2>Plataformas</h2><ul><li><strong>PlayStation 5</strong> y <strong>PS5 Pro</strong></li><li><strong>Xbox Series X|S</strong></li><li><strong>Xbox One y Xbox Series X|S mediante Xbox Cloud Gaming</strong>, desde el día del lanzamiento</li></ul>
<p>El juego en la nube de Xbox funciona con los ajustes de Xbox Series S. En el lanzamiento no incluía televisores, pero desde el 8 de diciembre de 2026 el juego también se transmite a Samsung Smart TV compatibles (modelos posteriores a 2021) mediante la app de Xbox en Samsung Gaming Hub, con una copia digital comprada en Xbox y un mando Bluetooth. PC y móviles siguen sin estar incluidos, y Rockstar no ha anunciado una versión para PC.</p>
<h2>A qué hora se desbloquea</h2><p>En PS5 el juego se desbloquea a la <strong>medianoche local</strong> de cada país. Nueva Zelanda es la primera y el resto del mundo sigue a medida que llega la medianoche a cada zona horaria. En Xbox, revisa la página de la tienda en tu consola para ver tu hora local.</p>
<h2>Nuestro consejo</h2><p>Haz la precarga ya, así la noche del lanzamiento solo esperas el desbloqueo y no una descarga de 200 GB. Nuestra guía de precarga explica cómo.</p>""",
   'pt': """<p><strong>Resposta rápida:</strong> GTA 6 sai em 19 de novembro de 2026. No PS5 libera à meia-noite do seu próprio fuso, então para a maioria é a noite do dia 18 para o 19. Espaço livre necessário: cerca de 212 GB no PS5 e 234 GB no Xbox Series X|S.</p>
<h2>A data</h2><p>Grand Theft Auto VI chega na <strong>quinta-feira, 19 de novembro de 2026</strong>.</p>
<h2>Plataformas</h2><ul><li><strong>PlayStation 5</strong> e <strong>PS5 Pro</strong></li><li><strong>Xbox Series X|S</strong></li><li><strong>Xbox One e Xbox Series X|S pelo Xbox Cloud Gaming</strong>, desde o dia do lançamento</li></ul>
<p>O jogo na nuvem do Xbox roda com as configurações do Xbox Series S. No lançamento não incluía TVs, mas desde 8 de dezembro de 2026 o jogo também é transmitido para Smart TVs Samsung compatíveis (modelos lançados depois de 2021) pelo app do Xbox no Samsung Gaming Hub, com uma cópia digital comprada no Xbox e um controle Bluetooth. PC e celular continuam de fora, e a Rockstar não anunciou versão para PC.</p>
<h2>Que horas libera</h2><p>No PS5 o jogo libera à <strong>meia-noite no horário local</strong> de cada país. A Nova Zelândia é a primeira, e o resto do mundo vem em seguida conforme a meia-noite chega em cada fuso. No Xbox, confira a página da loja no seu console para ver o horário local.</p>
<h2>Nossa dica</h2><p>Faça o pre-load agora, assim na noite do lançamento você só espera liberar e não um download de 200 GB. O nosso guia de pre-load mostra como.</p>"""}},
 {'slug': 'pre-load', 'cat': 'start', 'mins': 3, 'src': ['rs_preload', 'ps_preload', 'push_code'],
  'title': {'en': 'How to pre-load GTA 6, and how much space you need', 'es': 'Cómo hacer la precarga de GTA 6 y cuánto espacio necesitas', 'pt': 'Como fazer o pre-load de GTA 6 e quanto espaço você precisa'},
  'lede': {'en': 'Pre-loading is open on PS5 and Xbox Series X|S. Here is how to get the game installed before launch night.',
           'es': 'La precarga ya está abierta en PS5 y Xbox Series X|S. Así dejas el juego instalado antes de la noche del lanzamiento.',
           'pt': 'O pre-load já está aberto no PS5 e no Xbox Series X|S. Veja como deixar o jogo instalado antes da noite do lançamento.'},
  'body': {
   'en': """<p><strong>Quick answer:</strong> Open the game page in your PlayStation Store or Microsoft Store library and start the download. You need about 212 GB free on PS5 and 234 GB on Xbox Series X|S. Leave the console in rest mode so it finishes overnight.</p>
<h2>When it started</h2><ul><li><strong>PS5:</strong> from midnight local time on November 10, 2026.</li><li><strong>Xbox Series X|S:</strong> from 12 a.m. GMT on November 10, 2026, at the same moment worldwide.</li></ul>
<h2>Space you need</h2><p>Rockstar says the pre-load needs <strong>up to 212 GB</strong> of free space, depending on your console. Free up a little more than that, because installs need some room to unpack.</p>
<h2>Step by step</h2><ol><li>Pre-order the digital edition in the PlayStation Store or the Microsoft Store, if you have not yet.</li><li>Open the game's page in your library and start the download.</li><li>Leave the console in rest mode with downloads on, so it finishes overnight.</li><li>On launch day, connect once so the game can unlock.</li></ol>
<h2>Bought a physical copy?</h2><p>The boxed edition comes with a download code instead of a disc. Redeem the code in your console's store and the pre-load starts the same way.</p>
<h2>Common questions</h2>
<h3>Does the pre-load still matter now that the game is out?</h3><p>The pre-load window opened on November 10 so players could install before the November 19 launch. Now that the game has launched, the same page in your library simply downloads and installs it, and the size is the one Rockstar gave: up to 212 GB on PS5 and 234 GB on Xbox Series X|S.</p>
<h3>Why did my download stop or slow down?</h3><p>The most common causes are not specific to GTA 6. The console may have run out of free space while unpacking, rest mode may have downloads switched off, or the platform's servers may be busy on a big release day. Check the storage screen on your console first, then the download queue, and leave the console connected to the internet.</p>
<h3>Do I need to be online on launch day?</h3><p>Yes. As the steps above say, connect once on launch day so the game can unlock, even if every file is already installed.</p>
<h3>Which source should I trust for sizes and dates?</h3><p>The pre-load dates and sizes above come from Rockstar's own pre-load announcement and the PlayStation and Xbox pages we list as sources below. Sizes can change with a later patch, so the number on your console's store page is the one that counts.</p>
<p>Next, read our <a href="#g-release-date">release date guide</a> for platforms and unlock times, or the <a href="#g-editions">editions guide</a> if you have not decided what to buy.</p>""",
   'es': """<p><strong>Respuesta rápida:</strong> Abre la página del juego en tu biblioteca de PlayStation Store o Microsoft Store e inicia la descarga. Necesitas unos 212 GB libres en PS5 y 234 GB en Xbox Series X|S. Deja la consola en reposo para que termine durante la noche.</p>
<h2>Cuándo empezó</h2><ul><li><strong>PS5:</strong> desde la medianoche local del 10 de noviembre de 2026.</li><li><strong>Xbox Series X|S:</strong> desde las 12 a. m. GMT del 10 de noviembre de 2026, al mismo tiempo en todo el mundo.</li></ul>
<h2>Espacio necesario</h2><p>Rockstar indica que la precarga necesita <strong>hasta 212 GB</strong> libres, según la consola. Deja un poco más de espacio, porque la instalación necesita margen para descomprimir.</p>
<h2>Paso a paso</h2><ol><li>Reserva la edición digital en PlayStation Store o en Microsoft Store, si aún no lo hiciste.</li><li>Abre la página del juego en tu biblioteca e inicia la descarga.</li><li>Deja la consola en modo reposo con las descargas activas para que termine durante la noche.</li><li>El día del lanzamiento, conéctate una vez para que el juego se desbloquee.</li></ol>
<h2>¿Compraste la edición física?</h2><p>La edición en caja trae un código de descarga en lugar de un disco. Canjea el código en la tienda de tu consola y la precarga empieza igual.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Sigue importando la precarga ahora que el juego ya salió?</h3><p>La precarga se abrió el 10 de noviembre para que los jugadores instalaran el juego antes del lanzamiento del 19. Ahora que el juego ya salió, la misma página de tu biblioteca simplemente lo descarga y lo instala, con el tamaño que dio Rockstar: hasta 212 GB en PS5 y 234 GB en Xbox Series X|S.</p>
<h3>¿Por qué se detuvo o se hizo lenta mi descarga?</h3><p>Las causas más comunes no son exclusivas de GTA 6. La consola puede haberse quedado sin espacio al descomprimir, el modo reposo puede tener las descargas desactivadas, o los servidores de la plataforma pueden estar saturados en un día de gran estreno. Revisa primero la pantalla de almacenamiento de la consola, luego la cola de descargas, y deja la consola conectada a internet.</p>
<h3>¿Tengo que estar conectado el día del lanzamiento?</h3><p>Sí. Como indican los pasos de arriba, conéctate una vez el día del lanzamiento para que el juego se desbloquee, aunque todos los archivos ya estén instalados.</p>
<h3>¿Qué fuente conviene creer para tamaños y fechas?</h3><p>Las fechas y tamaños de la precarga vienen del anuncio de Rockstar y de las páginas de PlayStation y Xbox que listamos como fuentes. Los tamaños pueden cambiar con un parche posterior, así que vale el número de la página de la tienda de tu consola.</p>
<p>Sigue con nuestra <a href="#g-release-date">guía de la fecha de lanzamiento</a> para ver plataformas y horarios de desbloqueo, o con la <a href="#g-editions">guía de ediciones</a> si aún no decidiste qué comprar.</p>""",
   'pt': """<p><strong>Resposta rápida:</strong> Abra a página do jogo na biblioteca da PlayStation Store ou Microsoft Store e inicie o download. Você precisa de cerca de 212 GB livres no PS5 e 234 GB no Xbox Series X|S. Deixe o console em repouso para terminar durante a noite.</p>
<h2>Quando começou</h2><ul><li><strong>PS5:</strong> a partir da meia-noite no horário local de 10 de novembro de 2026.</li><li><strong>Xbox Series X|S:</strong> a partir de 0h GMT de 10 de novembro de 2026, no mesmo momento no mundo todo.</li></ul>
<h2>Espaço necessário</h2><p>A Rockstar informa que o pre-load precisa de <strong>até 212 GB</strong> livres, dependendo do console. Deixe um pouco mais de espaço, porque a instalação precisa de folga para descompactar.</p>
<h2>Passo a passo</h2><ol><li>Faça a pré-venda da edição digital na PlayStation Store ou na Microsoft Store, se ainda não fez.</li><li>Abra a página do jogo na sua biblioteca e inicie o download.</li><li>Deixe o console em modo de repouso com os downloads ligados, para terminar durante a noite.</li><li>No dia do lançamento, conecte-se uma vez para o jogo liberar.</li></ol>
<h2>Comprou a edição física?</h2><p>A edição em caixa vem com um código de download em vez de disco. Resgate o código na loja do console e o pre-load começa do mesmo jeito.</p>
<h2>Perguntas frequentes</h2>
<h3>O pre-load ainda importa agora que o jogo já saiu?</h3><p>O pre-load abriu em 10 de novembro para os jogadores instalarem antes do lançamento de 19. Agora que o jogo já saiu, a mesma página da biblioteca simplesmente baixa e instala o jogo, com o tamanho informado pela Rockstar: até 212 GB no PS5 e 234 GB no Xbox Series X|S.</p>
<h3>Por que meu download parou ou ficou lento?</h3><p>As causas mais comuns não são exclusivas de GTA 6. O console pode ter ficado sem espaço ao descompactar, o modo de repouso pode estar com downloads desligados, ou os servidores da plataforma podem estar sobrecarregados num dia de grande lançamento. Confira primeiro a tela de armazenamento do console, depois a fila de downloads, e deixe o console conectado à internet.</p>
<h3>Preciso estar online no dia do lançamento?</h3><p>Sim. Como dizem os passos acima, conecte-se uma vez no dia do lançamento para o jogo liberar, mesmo que todos os arquivos já estejam instalados.</p>
<h3>Em qual fonte confiar para tamanhos e datas?</h3><p>As datas e tamanhos do pre-load vêm do anúncio da Rockstar e das páginas da PlayStation e do Xbox que listamos como fontes. Os tamanhos podem mudar com um patch posterior, então vale o número da página da loja do seu console.</p>
<p>Continue com o nosso <a href="#g-release-date">guia da data de lançamento</a> para ver plataformas e horários de liberação, ou com o <a href="#g-editions">guia de edições</a> se ainda não decidiu o que comprar.</p>"""}},
 {'slug': 'trailers', 'cat': 'start', 'mins': 2, 'upd': '2026-11-30', 'src': ['wikily', 'gtaintel_t'], 'videos': ['QdBZY2fkU-0', 'VQRLujxTm3c', 'tJbzMqJGH4k', 'rz1B4B2yBZY'],
  'title': {'en': 'Every official GTA 6 trailer, in order', 'es': 'Todos los tráilers oficiales de GTA 6, en orden', 'pt': 'Todos os trailers oficiais de GTA 6, em ordem'},
  'lede': {'en': 'Four official videos from Rockstar, from the first reveal to the launch trailer. Watch them all right here.',
           'es': 'Cuatro videos oficiales de Rockstar, del primer anuncio al tráiler de lanzamiento. Míralos todos aquí.',
           'pt': 'Quatro vídeos oficiais da Rockstar, do primeiro anúncio ao trailer de lançamento. Assista a todos aqui mesmo.'},
  'body': {
   'en': """<ol class="tl"><li><strong>Trailer 1</strong> &middot; December 4, 2023. The first look at Lucia, Jason and Vice City.</li><li><strong>Trailer 2</strong> &middot; May 6, 2025. More of Jason and Lucia's story and a wider look at Leonida.</li><li><strong>An Extended Look</strong> &middot; August 27, 2026. About 26 minutes of in-game footage, the longest look at the game before launch.</li><li><strong>Launch Trailer</strong> &middot; October 2026. The final trailer before release on November 19.</li></ol>
<p>Rockstar has released no Trailer 3; the extended look and the launch trailer came instead.</p>
<h2>Trailer 1 vs Trailer 2: what changed</h2>
<ul><li><strong>Where it ran.</strong> Trailer 1 was a YouTube exclusive. Trailer 2 went out on all the major platforms at once.</li>
<li><strong>Reach.</strong> GTAintel reports about 93 million views in the first 24 hours for Trailer 1 and about 475 million for Trailer 2.</li>
<li><strong>Music.</strong> Trailer 1 was set to Tom Petty's &ldquo;Love Is a Long Road.&rdquo;</li>
<li><strong>Characters.</strong> Trailer 1 introduced Lucia. Trailer 2 brought in Jason as her partner and put a wider supporting cast in view.</li>
<li><strong>Places.</strong> Trailer 1 stayed mostly in Vice City. Trailer 2 showed much more of Leonida: wetlands, the keys and rural backcountry.</li>
<li><strong>What stayed the same.</strong> The setting, Lucia at the center, and a tone of crime, satire and sun-soaked excess.</li></ul>
<h2>How to watch them</h2><p>Watch in release order: Trailer 1 for the tone, Trailer 2 for the story and the map, then the extended look for how the game actually plays. Then read our guides on <a href="#g-jason-and-lucia">Jason and Lucia</a> and <a href="#g-leonida-regions">Leonida's regions</a> to put names to what you saw.</p>""",
   'es': """<ol class="tl"><li><strong>Tráiler 1</strong> &middot; 4 de diciembre de 2023. El primer vistazo a Lucia, Jason y Vice City.</li><li><strong>Tráiler 2</strong> &middot; 6 de mayo de 2025. Más de la historia de Jason y Lucia y una mirada más amplia a Leonida.</li><li><strong>An Extended Look</strong> &middot; 27 de agosto de 2026. Unos 26 minutos de imágenes del juego, la mirada más larga antes del lanzamiento.</li><li><strong>Tráiler de lanzamiento</strong> &middot; octubre de 2026. El último tráiler antes del estreno el 19 de noviembre.</li></ol>
<p>Rockstar no ha publicado un Tráiler 3; en su lugar llegaron el vistazo extendido y el tráiler de lanzamiento.</p>
<h2>Tráiler 1 frente a Tráiler 2: qué cambió</h2>
<ul><li><strong>Dónde salió.</strong> El Tráiler 1 fue exclusivo de YouTube. El Tráiler 2 salió en todas las plataformas principales al mismo tiempo.</li>
<li><strong>Alcance.</strong> GTAintel informa de unos 93 millones de vistas en las primeras 24 horas del Tráiler 1 y de unos 475 millones en las del Tráiler 2.</li>
<li><strong>Música.</strong> El Tráiler 1 usó «Love Is a Long Road», de Tom Petty.</li>
<li><strong>Personajes.</strong> El Tráiler 1 presentó a Lucia. El Tráiler 2 sumó a Jason como su pareja y mostró un reparto secundario más amplio.</li>
<li><strong>Lugares.</strong> El Tráiler 1 se quedó sobre todo en Vice City. El Tráiler 2 enseñó mucho más de Leonida: humedales, los cayos y la zona rural.</li>
<li><strong>Lo que no cambió.</strong> El escenario, Lucia en el centro y un tono de crimen, sátira y exceso bajo el sol.</li></ul>
<h2>Cómo verlos</h2><p>Míralos en orden de estreno: el Tráiler 1 para el tono, el Tráiler 2 para la historia y el mapa, y después el vistazo extendido para ver cómo se juega de verdad. Luego lee nuestras guías sobre <a href="#g-jason-and-lucia">Jason y Lucia</a> y las <a href="#g-leonida-regions">regiones de Leonida</a> para ponerle nombre a lo que viste.</p>""",
   'pt': """<ol class="tl"><li><strong>Trailer 1</strong> &middot; 4 de dezembro de 2023. O primeiro olhar sobre Lucia, Jason e Vice City.</li><li><strong>Trailer 2</strong> &middot; 6 de maio de 2025. Mais da história de Jason e Lucia e uma visão maior de Leonida.</li><li><strong>An Extended Look</strong> &middot; 27 de agosto de 2026. Cerca de 26 minutos de imagens do jogo, a maior amostra antes do lançamento.</li><li><strong>Trailer de lançamento</strong> &middot; outubro de 2026. O último trailer antes da estreia em 19 de novembro.</li></ol>
<p>A Rockstar não lançou um Trailer 3; no lugar dele vieram o vídeo estendido e o trailer de lançamento.</p>
<h2>Trailer 1 x Trailer 2: o que mudou</h2>
<ul><li><strong>Onde saiu.</strong> O Trailer 1 foi exclusivo do YouTube. O Trailer 2 saiu em todas as plataformas principais ao mesmo tempo.</li>
<li><strong>Alcance.</strong> O GTAintel informa cerca de 93 milhões de views nas primeiras 24 horas do Trailer 1 e cerca de 475 milhões nas do Trailer 2.</li>
<li><strong>Música.</strong> O Trailer 1 usou «Love Is a Long Road», de Tom Petty.</li>
<li><strong>Personagens.</strong> O Trailer 1 apresentou Lucia. O Trailer 2 trouxe Jason como parceiro dela e mostrou um elenco de apoio maior.</li>
<li><strong>Lugares.</strong> O Trailer 1 ficou principalmente em Vice City. O Trailer 2 mostrou muito mais de Leonida: áreas alagadas, as ilhas e o interior.</li>
<li><strong>O que não mudou.</strong> O cenário, Lucia no centro e um tom de crime, sátira e excesso sob o sol.</li></ul>
<h2>Como assistir</h2><p>Assista na ordem de lançamento: o Trailer 1 para o clima, o Trailer 2 para a história e o mapa, e depois o vídeo estendido para ver como o jogo realmente funciona. Em seguida leia nossos guias sobre <a href="#g-jason-and-lucia">Jason e Lucia</a> e as <a href="#g-leonida-regions">regiões de Leonida</a> para dar nome ao que você viu.</p>"""}},
 {'slug': 'leonida-regions', 'cat': 'start', 'mins': 3, 'upd': '2026-11-30', 'src': ['gfinity'],
  'title': {'en': "Leonida's six confirmed regions, explained", 'es': 'Las seis regiones confirmadas de Leonida, explicadas', 'pt': 'As seis regiões confirmadas de Leonida, explicadas'},
  'lede': {'en': 'Rockstar has named six places in its Florida-inspired state. Here is what each one is like.',
           'es': 'Rockstar ha nombrado seis lugares de su estado inspirado en Florida. Así es cada uno.',
           'pt': 'A Rockstar já nomeou seis lugares do seu estado inspirado na Flórida. Veja como é cada um.'},
  'body': {
   'en': """<h2>Vice City</h2><p>The state's sun and fun capital: white-sand beaches, pastel art deco, busy neighborhoods and street markets. Named spots include Ocean Beach (white sand and pastel art deco), Little Cube (busy bakeries) and the Tisha-Wocka flea market, known for bootleg luxury goods. The mood is glamour, hustle and greed.</p>
<h2>Leonida Keys</h2><p>A chain of tropical islands with a laid-back mood and lively bars. The water is beautiful, and not always safe. Expect bars and yachts at the port, and a region Rockstar describes as having the most beautiful and dangerous waters in America.</p>
<h2>Grassrivers</h2><p>Wetlands that recall the Everglades, with alligators and pink flamingos at the surface, and deadlier predators and stranger creatures deeper in the mangroves. Rockstar's own line is that the surface hides dangers.</p>
<h2>Port Gellhorn</h2><p>Leonida's forgotten coast: cheap motels, closed attractions and empty strip malls in a town that has seen better days. The Starlet Motel appears in Rockstar's imagery, dirt biking is part of the local scene, and the advice is to keep your wallet close.</p>
<h2>Ambrosia</h2><p>An industrial area built around the Allied Crystal sugar refinery, the town's main employer, with a local biker gang close by supplying much of what the community needs. It leans on old-school American industry and values.</p>
<h2>Mount Kalaga</h2><p>A national park on the northern border, known for hunting, fishing and off-road trails, with winding roads through rocky hills. Its backwoods are home to loners, from hillbilly mystics to paranoid radicals living off the government's radar.</p>
<p>See where they sit on <a href="#map">our map of Leonida</a>.</p>""",
   'es': """<h2>Vice City</h2><p>La capital del sol y la diversión del estado: playas de arena blanca, art déco en tonos pastel, barrios llenos de vida y mercados callejeros. Entre los lugares con nombre están Ocean Beach (arena blanca y art déco pastel), Little Cube (panaderías siempre llenas) y el mercadillo Tisha-Wocka, conocido por sus artículos de lujo falsificados. El ambiente es de glamour, buscavidas y codicia.</p>
<h2>Leonida Keys</h2><p>Una cadena de islas tropicales con ambiente relajado y bares animados. El agua es preciosa, y no siempre segura. En el puerto hay bares y yates, y Rockstar describe la región como la de las aguas más bellas y más peligrosas de Estados Unidos.</p>
<h2>Grassrivers</h2><p>Humedales que recuerdan a los Everglades, con caimanes y flamencos en la superficie, y depredadores más peligrosos y criaturas más extrañas en lo profundo de los manglares. La frase de Rockstar es que la superficie esconde peligros.</p>
<h2>Port Gellhorn</h2><p>La costa olvidada de Leonida: moteles baratos, atracciones cerradas y centros comerciales vacíos en un pueblo que vivió tiempos mejores. El Starlet Motel aparece en las imágenes de Rockstar, el motocross forma parte de la escena local y el consejo es no soltar la cartera.</p>
<h2>Ambrosia</h2><p>Una zona industrial construida alrededor de la refinería de azúcar Allied Crystal, el principal empleador del pueblo, con una banda de motociclistas cerca que aporta buena parte de lo que necesita la comunidad. Se apoya en la industria y los valores de la vieja Norteamérica.</p>
<h2>Mount Kalaga</h2><p>Un parque nacional en la frontera norte, conocido por la caza, la pesca y las rutas todoterreno, con carreteras sinuosas entre colinas rocosas. En sus bosques viven solitarios, desde místicos de las montañas hasta radicales paranoicos que viven fuera del radar del gobierno.</p>
<p>Mira dónde está cada una en <a href="#map">nuestro mapa de Leonida</a>.</p>""",
   'pt': """<h2>Vice City</h2><p>A capital do sol e da diversão do estado: praias de areia branca, art déco em tons pastel, bairros agitados e feiras de rua. Entre os lugares com nome estão Ocean Beach (areia branca e art déco pastel), Little Cube (padarias sempre cheias) e a feira Tisha-Wocka, conhecida por artigos de luxo falsificados. O clima é de glamour, corre-corre e ganância.</p>
<h2>Leonida Keys</h2><p>Uma cadeia de ilhas tropicais com clima tranquilo e bares animados. A água é linda, e nem sempre segura. No porto há bares e iates, e a Rockstar descreve a região como a das águas mais bonitas e mais perigosas dos Estados Unidos.</p>
<h2>Grassrivers</h2><p>Áreas alagadas que lembram os Everglades, com jacarés e flamingos na superfície, e predadores mais perigosos e criaturas mais estranhas no fundo dos manguezais. A frase da Rockstar é que a superfície esconde perigos.</p>
<h2>Port Gellhorn</h2><p>A costa esquecida de Leonida: motéis baratos, atrações fechadas e centros comerciais vazios numa cidade que já viu dias melhores. O Starlet Motel aparece nas imagens da Rockstar, o motocross faz parte da cena local e o conselho é manter a carteira por perto.</p>
<h2>Ambrosia</h2><p>Uma área industrial em volta da refinaria de açúcar Allied Crystal, a principal empregadora da cidade, com uma gangue de motoqueiros por perto que fornece boa parte do que a comunidade precisa. Apoia-se na indústria e nos valores da velha América.</p>
<h2>Mount Kalaga</h2><p>Um parque nacional na fronteira norte, conhecido por caça, pesca e trilhas off-road, com estradas sinuosas entre colinas rochosas. Nas suas matas vivem solitários, de místicos do interior a radicais paranoicos que vivem fora do radar do governo.</p>
<p>Veja onde fica cada uma no <a href="#map">nosso mapa de Leonida</a>.</p>"""}},
]

PAGESX = {
 'about': {'title': {'en': 'About Five Star Daily', 'es': 'Sobre Five Star Daily', 'pt': 'Sobre o Five Star Daily'},
  'body': {
   'en': """<p>Five Star Daily is an independent fan site about Grand Theft Auto VI, made by fans for players in English, Spanish and Portuguese.</p>
<h2>What you will find here</h2><ul><li>Live streams and new videos from creators, gathered in one place and playable right on the page.</li><li>Daily news, with short summaries we write ourselves and a link to every original source.</li><li>Guides written by our team, updated as the game changes.</li><li>An interactive map of Leonida and a 100% checklist that saves your progress on your own device.</li></ul>
<h2>How we work</h2><p>We write our own text and never copy articles. When we report news, we name the source and link to it. If you spot a mistake, write to us and we will fix it.</p>
<h2>Our editorial policy</h2><p>Every news item starts from a named source: an official Rockstar or platform post, or a report from an established outlet. We summarise what the source says, add context from what is already confirmed, and clearly separate confirmed facts from rumours and leaks. We do not publish unverified claims as fact, and we do not invent numbers or quotes. Each item links to the original so you can read it yourself.</p>
<h2>How we make guides</h2><p>Guides are written from the released game, official material and what we play ourselves. We revise them when a patch or new information changes the answer, and each guide shows its last update.</p>
<h2>Corrections</h2><p>If something is wrong or out of date, email <a href="mailto:contact@fivestardaily.com">contact@fivestardaily.com</a> with the page and what should change. We fix confirmed errors quickly and update the page.</p>
<h2>How the site is funded</h2><p>The site is free to read. We may show advertising to cover hosting and the time it takes to run it. Ads never decide what we cover or what we say.</p>
 with, endorsed or sponsored by Rockstar Games or Take-Two Interactive. Grand Theft Auto and related names are trademarks of their owners. Videos belong to their creators and play through YouTube.</p>""",
   'es': """<p>Five Star Daily es un sitio independiente de fans sobre Grand Theft Auto VI, hecho por fans para jugadores en inglés, español y portugués.</p>
<h2>Qué encontrarás aquí</h2><ul><li>Transmisiones en vivo y videos nuevos de creadores, reunidos en un solo lugar y reproducibles en la propia página.</li><li>Noticias diarias, con resúmenes breves escritos por nosotros y un enlace a cada fuente original.</li><li>Guías escritas por nuestro equipo, actualizadas a medida que cambia el juego.</li><li>Un mapa interactivo de Leonida y un checklist 100% que guarda tu progreso en tu propio dispositivo.</li></ul>
<h2>Cómo trabajamos</h2><p>Escribimos nuestros propios textos y nunca copiamos artículos. Cuando informamos una noticia, nombramos la fuente y la enlazamos. Si ves un error, escríbenos y lo corregimos.</p>
<h2>Nuestra política editorial</h2><p>Cada noticia parte de una fuente con nombre: una publicación oficial de Rockstar o de la plataforma, o un reporte de un medio establecido. Resumimos lo que dice la fuente, añadimos contexto de lo ya confirmado y separamos con claridad los hechos confirmados de los rumores y filtraciones. No publicamos afirmaciones sin verificar como hechos ni inventamos cifras o citas. Cada noticia enlaza al original.</p>
<h2>Cómo hacemos las guías</h2><p>Las guías se escriben a partir del juego lanzado, material oficial y lo que jugamos nosotros. Las revisamos cuando un parche o información nueva cambia la respuesta, y cada guía muestra su última actualización.</p>
<h2>Correcciones</h2><p>Si algo es incorrecto o está desactualizado, escribe a <a href="mailto:contact@fivestardaily.com">contact@fivestardaily.com</a> indicando la página y qué debe cambiar. Corregimos con rapidez los errores confirmados.</p>
<h2>Cómo se financia el sitio</h2><p>El sitio es gratis. Podemos mostrar publicidad para cubrir el alojamiento y el tiempo que lleva mantenerlo. Los anuncios nunca deciden qué cubrimos ni qué decimos.</p>
, respaldado ni patrocinado por Rockstar Games ni Take-Two Interactive. Grand Theft Auto y los nombres relacionados son marcas de sus dueños. Los videos pertenecen a sus creadores y se reproducen a través de YouTube.</p>""",
   'pt': """<p>O Five Star Daily é um site independente de fãs sobre Grand Theft Auto VI, feito por fãs para jogadores em inglês, espanhol e português.</p>
<h2>O que você encontra aqui</h2><ul><li>Lives e vídeos novos de criadores, reunidos num só lugar e tocando na própria página.</li><li>Notícias diárias, com resumos curtos escritos por nós e o link para cada fonte original.</li><li>Guias escritos pela nossa equipe, atualizados conforme o jogo muda.</li><li>Um mapa interativo de Leonida e um checklist 100% que salva o seu progresso no seu próprio aparelho.</li></ul>
<h2>Como trabalhamos</h2><p>Escrevemos nossos próprios textos e nunca copiamos matérias. Quando damos uma notícia, citamos a fonte e colocamos o link. Se encontrar um erro, escreva para nós que a gente corrige.</p>
<h2>Nossa política editorial</h2><p>Toda notícia parte de uma fonte citada: uma publicação oficial da Rockstar ou da plataforma, ou uma matéria de um veículo consolidado. Resumimos o que a fonte diz, acrescentamos contexto do que já está confirmado e separamos com clareza fatos confirmados de rumores e vazamentos. Não publicamos afirmações não verificadas como fato e não inventamos números ou citações. Cada notícia linka o original.</p>
<h2>Como fazemos os guias</h2><p>Os guias são escritos a partir do jogo lançado, de material oficial e do que a gente joga. Revisamos quando um patch ou informação nova muda a resposta, e cada guia mostra a última atualização.</p>
<h2>Correções</h2><p>Se algo estiver errado ou desatualizado, escreva para <a href="mailto:contact@fivestardaily.com">contact@fivestardaily.com</a> com a página e o que deve mudar. Corrigimos rápido os erros confirmados.</p>
<h2>Como o site se financia</h2><p>O site é gratuito. Podemos exibir anúncios para cobrir a hospedagem e o tempo de manutenção. Os anúncios nunca definem o que cobrimos nem o que dizemos.</p>
, aprovação nem patrocínio da Rockstar Games ou da Take-Two Interactive. Grand Theft Auto e os nomes relacionados são marcas dos seus donos. Os vídeos pertencem aos seus criadores e tocam pelo YouTube.</p>"""}},
 'contact': {'title': {'en': 'Contact', 'es': 'Contacto', 'pt': 'Contato'},
  'body': {
   'en': f"""<p>Questions, corrections, partnership ideas or a video you think we should feature? Email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p><p>We read every message and usually reply within two business days.</p><p>If you are a creator and want your video removed from the site, send us the link and we will take it down.</p>
<h2>What to include</h2><p>For a correction, tell us the page and what is wrong, ideally with a source. For a news tip, send the link to the original report. For copyright or removal requests, include the page address and who owns the content. For advertising or partnerships, tell us about your project and timing.</p>
<h2>Who answers</h2><p>Five Star Daily is run by a small independent team. Email is the only contact channel; we never ask for passwords or payment details by email. You can also follow us on Instagram at @fivestardaily.news.</p>""",
   'es': f"""<p>¿Preguntas, correcciones, ideas de colaboración o un video que deberíamos destacar? Escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p><p>Leemos todos los mensajes y solemos responder en dos días hábiles.</p><p>Si eres creador y quieres que quitemos tu video del sitio, envíanos el enlace y lo retiramos.</p>
<h2>Qué incluir</h2><p>Para una corrección, indica la página y qué está mal, idealmente con una fuente. Para una pista de noticia, envía el enlace al reporte original. Para solicitudes de derechos de autor o retiro, incluye la dirección de la página y quién es el dueño del contenido. Para publicidad o alianzas, cuéntanos tu proyecto y los tiempos.</p>
<h2>Quién responde</h2><p>Five Star Daily lo maneja un equipo independiente pequeño. El correo es el único canal de contacto; nunca pedimos contraseñas ni datos de pago por correo. También puedes seguirnos en Instagram: @fivestardaily.news.</p>""",
   'pt': f"""<p>Dúvidas, correções, ideias de parceria ou um vídeo que a gente deveria destacar? Escreva para <a href="mailto:{EMAIL}">{EMAIL}</a>.</p><p>Lemos todas as mensagens e costumamos responder em até dois dias úteis.</p><p>Se você é criador e quer que o seu vídeo saia do site, mande o link que a gente retira.</p>
<h2>O que incluir</h2><p>Para uma correção, diga a página e o que está errado, de preferência com uma fonte. Para uma dica de notícia, mande o link da matéria original. Para pedidos de direitos autorais ou remoção, inclua o endereço da página e quem é o dono do conteúdo. Para publicidade ou parcerias, conte sobre o seu projeto e os prazos.</p>
<h2>Quem responde</h2><p>O Five Star Daily é tocado por uma pequena equipe independente. O e-mail é o único canal de contato; nunca pedimos senhas nem dados de pagamento por e-mail. Você também pode nos seguir no Instagram: @fivestardaily.news.</p>"""}},
 'privacy': {'title': {'en': 'Privacy policy', 'es': 'Política de privacidad', 'pt': 'Política de privacidade'},
  'body': {
   'en': f"""<p class="upd">Last updated: November 13, 2026</p>
<p>This policy explains what information Five Star Daily (fivestardaily.com) collects and how it is used.</p>
<h2>Information you give us</h2><p>We do not ask you to create an account. If you email us, we use your address and message only to reply.</p>
<h2>Information stored on your device</h2><p>Your language, time-of-day setting, cursor choice and checklist progress are saved in your own browser's local storage. They never leave your device and you can clear them at any time in your browser settings.</p>
<h2>Advertising</h2><p>We use Google AdSense to show ads. Google and its partners use cookies to serve ads based on your visits to this and other sites. You can turn off personalized advertising in <a href="https://adssettings.google.com" target="_blank" rel="noopener">Google Ads Settings</a>, and learn more in <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">how Google uses information from sites that use its services</a>. Visitors in the European Economic Area, the UK and Switzerland are asked for consent before personalized ads are shown.</p>
<h2>Analytics</h2><p>We use Google Analytics to count visits and see which pages are popular. It uses cookies and collects information such as pages viewed, device type and approximate location. It does not tell us who you are. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics opt-out add-on</a>.</p>
<h2>Videos</h2><p>Videos play through YouTube's privacy-enhanced mode. YouTube does not set cookies until you press play; after that, YouTube's own privacy policy applies.</p>
<h2>Other services</h2><p>Fonts load from Google Fonts. Our hosting provider keeps standard server logs, such as IP address and browser type, for security.</p>
<h2>Children</h2><p>This site is about a game rated for mature audiences and is not directed at children under 13. We do not knowingly collect information from them.</p>
<h2>Your rights</h2><p>Depending on where you live, you may have the right to access or delete data about you. Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will help.</p>
<h2>Changes</h2><p>If we change this policy, we will update the date at the top of this page.</p>""",
   'es': f"""<p class="upd">Última actualización: 13 de noviembre de 2026</p>
<p>Esta política explica qué información recopila Five Star Daily (fivestardaily.com) y cómo se usa.</p>
<h2>Información que nos das</h2><p>No pedimos crear una cuenta. Si nos escribes por correo, usamos tu dirección y tu mensaje solo para responderte.</p>
<h2>Información guardada en tu dispositivo</h2><p>Tu idioma, el ajuste de hora del día, el cursor elegido y el progreso del checklist se guardan en el almacenamiento local de tu propio navegador. Nunca salen de tu dispositivo y puedes borrarlos cuando quieras en la configuración del navegador.</p>
<h2>Publicidad</h2><p>Usamos Google AdSense para mostrar anuncios. Google y sus socios usan cookies para mostrar anuncios según tus visitas a este y otros sitios. Puedes desactivar la publicidad personalizada en la <a href="https://adssettings.google.com" target="_blank" rel="noopener">configuración de anuncios de Google</a> y saber más sobre <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">cómo usa Google la información de los sitios que usan sus servicios</a>. A los visitantes del Espacio Económico Europeo, el Reino Unido y Suiza se les pide consentimiento antes de mostrar anuncios personalizados.</p>
<h2>Analítica</h2><p>Usamos Google Analytics para contar visitas y ver qué páginas son populares. Usa cookies y recoge datos como las páginas vistas, el tipo de dispositivo y la ubicación aproximada. No nos dice quién eres. Puedes desactivarlo con el <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">complemento de inhabilitación de Google Analytics</a>.</p>
<h2>Videos</h2><p>Los videos se reproducen con el modo de privacidad mejorada de YouTube. YouTube no instala cookies hasta que pulsas reproducir; desde ese momento se aplica la política de privacidad de YouTube.</p>
<h2>Otros servicios</h2><p>Las fuentes se cargan desde Google Fonts. Nuestro proveedor de alojamiento guarda registros estándar del servidor, como la dirección IP y el tipo de navegador, por seguridad.</p>
<h2>Menores</h2><p>Este sitio trata de un juego clasificado para público adulto y no está dirigido a menores de 13 años. No recopilamos a sabiendas información de ellos.</p>
<h2>Tus derechos</h2><p>Según dónde vivas, puedes tener derecho a acceder a tus datos o pedir que se borren. Escribe a <a href="mailto:{EMAIL}">{EMAIL}</a> y te ayudamos.</p>
<h2>Cambios</h2><p>Si cambiamos esta política, actualizaremos la fecha al inicio de esta página.</p>""",
   'pt': f"""<p class="upd">Última atualização: 13 de novembro de 2026</p>
<p>Esta política explica quais informações o Five Star Daily (fivestardaily.com) coleta e como elas são usadas.</p>
<h2>Informações que você nos dá</h2><p>Não pedimos para criar conta. Se você nos mandar um e-mail, usamos o seu endereço e a sua mensagem só para responder.</p>
<h2>Informações salvas no seu aparelho</h2><p>O seu idioma, a configuração de hora do dia, o cursor escolhido e o progresso do checklist ficam salvos no armazenamento local do seu próprio navegador. Eles nunca saem do seu aparelho e você pode apagá-los quando quiser nas configurações do navegador.</p>
<h2>Publicidade</h2><p>Usamos o Google AdSense para exibir anúncios. O Google e seus parceiros usam cookies para mostrar anúncios com base nas suas visitas a este e a outros sites. Você pode desativar a publicidade personalizada nas <a href="https://adssettings.google.com" target="_blank" rel="noopener">configurações de anúncios do Google</a> e saber mais sobre <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">como o Google usa informações de sites que usam seus serviços</a>. Visitantes do Espaço Econômico Europeu, do Reino Unido e da Suíça recebem um pedido de consentimento antes de verem anúncios personalizados.</p>
<h2>Análise de audiência</h2><p>Usamos o Google Analytics para contar visitas e ver quais páginas são mais vistas. Ele usa cookies e coleta dados como páginas vistas, tipo de aparelho e localização aproximada. Ele não nos diz quem você é. Você pode desativar com o <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">complemento de desativação do Google Analytics</a>.</p>
<h2>Vídeos</h2><p>Os vídeos tocam pelo modo de privacidade aprimorada do YouTube. O YouTube não grava cookies até você apertar o play; a partir daí vale a política de privacidade do próprio YouTube.</p>
<h2>Outros serviços</h2><p>As fontes carregam do Google Fonts. O nosso provedor de hospedagem guarda registros padrão do servidor, como endereço IP e tipo de navegador, por segurança.</p>
<h2>Crianças</h2><p>Este site trata de um jogo classificado para público adulto e não é voltado a menores de 13 anos. Não coletamos intencionalmente informações deles.</p>
<h2>Seus direitos</h2><p>Dependendo de onde você mora, pode ter o direito de acessar ou pedir a exclusão dos seus dados. Escreva para <a href="mailto:{EMAIL}">{EMAIL}</a> que a gente ajuda.</p>
<h2>Mudanças</h2><p>Se mudarmos esta política, atualizamos a data no topo desta página.</p>"""}},
 'terms': {'title': {'en': 'Terms of use', 'es': 'Términos de uso', 'pt': 'Termos de uso'},
  'body': {
   'en': f"""<p class="upd">Last updated: November 13, 2026</p>
<p>By using Five Star Daily you agree to these terms.</p>
<h2>Fan site</h2><p>Five Star Daily is an unofficial fan site. It is not affiliated with Rockstar Games or Take-Two Interactive. All game names, logos and images belong to their owners.</p>
<h2>Our content</h2><p>Guides, summaries and other text written by Five Star Daily are ours. You may quote short parts with a link back to the page.</p>
<h2>Third-party content</h2><p>Videos, streams and linked articles belong to their creators and publishers. We show videos through YouTube's player and link news to its original source. We are not responsible for content on other sites.</p>
<h2>No guarantees</h2><p>We work to keep information accurate, but games change and mistakes happen. The site is provided as is, without warranties.</p>
<h2>Removal requests</h2><p>If you own content shown here and want it removed, email <a href="mailto:{EMAIL}">{EMAIL}</a> with the link.</p>
<h2>Changes</h2><p>We may update these terms. The date at the top shows the latest version.</p>""",
   'es': f"""<p class="upd">Última actualización: 13 de noviembre de 2026</p>
<p>Al usar Five Star Daily aceptas estos términos.</p>
<h2>Sitio de fans</h2><p>Five Star Daily es un sitio de fans no oficial. No está afiliado a Rockstar Games ni a Take-Two Interactive. Todos los nombres, logotipos e imágenes del juego pertenecen a sus dueños.</p>
<h2>Nuestro contenido</h2><p>Las guías, los resúmenes y demás textos escritos por Five Star Daily son nuestros. Puedes citar fragmentos breves con un enlace a la página.</p>
<h2>Contenido de terceros</h2><p>Los videos, las transmisiones y los artículos enlazados pertenecen a sus creadores y medios. Mostramos los videos con el reproductor de YouTube y enlazamos cada noticia a su fuente original. No somos responsables del contenido de otros sitios.</p>
<h2>Sin garantías</h2><p>Trabajamos para que la información sea correcta, pero los juegos cambian y los errores pasan. El sitio se ofrece tal cual, sin garantías.</p>
<h2>Solicitudes de retiro</h2><p>Si eres dueño de un contenido que aparece aquí y quieres que lo quitemos, escribe a <a href="mailto:{EMAIL}">{EMAIL}</a> con el enlace.</p>
<h2>Cambios</h2><p>Podemos actualizar estos términos. La fecha al inicio indica la versión más reciente.</p>""",
   'pt': f"""<p class="upd">Última atualização: 13 de novembro de 2026</p>
<p>Ao usar o Five Star Daily você concorda com estes termos.</p>
<h2>Site de fã</h2><p>O Five Star Daily é um site de fã não oficial. Não tem ligação com a Rockstar Games nem com a Take-Two Interactive. Todos os nomes, logotipos e imagens do jogo pertencem aos seus donos.</p>
<h2>Nosso conteúdo</h2><p>Os guias, os resumos e os demais textos escritos pelo Five Star Daily são nossos. Você pode citar trechos curtos com um link para a página.</p>
<h2>Conteúdo de terceiros</h2><p>Vídeos, lives e matérias com link pertencem aos seus criadores e veículos. Mostramos os vídeos pelo player do YouTube e linkamos cada notícia à fonte original. Não respondemos pelo conteúdo de outros sites.</p>
<h2>Sem garantias</h2><p>Trabalhamos para manter as informações corretas, mas jogos mudam e erros acontecem. O site é oferecido como está, sem garantias.</p>
<h2>Pedidos de remoção</h2><p>Se você é dono de um conteúdo exibido aqui e quer que ele saia, escreva para <a href="mailto:{EMAIL}">{EMAIL}</a> com o link.</p>
<h2>Mudanças</h2><p>Podemos atualizar estes termos. A data no topo mostra a versão mais recente.</p>"""}},
}
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
_N = json.load(open(os.path.join(HERE, 'news.json')))
S.update(_N['S']); NEWS = sorted(_N['NEWS'], key=lambda n: n['date'], reverse=True)
from guides2 import S2, G2
S.update(S2); GUIDES = GUIDES + G2
from guides3 import S3, G3
S.update(S3); GUIDES = GUIDES + G3
from guides4 import S4, G4
S.update(S4); GUIDES = GUIDES + G4
json.dump({'S': S, 'GUIDES': GUIDES, 'NEWS': NEWS, 'PAGES': PAGESX, 'EMAIL': EMAIL}, open(os.path.join(HERE, 'content.json'), 'w'), ensure_ascii=False)
print('ok')
