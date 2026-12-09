"""Fourth batch: post-launch questions people actually search. Facts only from the cited sources (checked Nov 25, 2026)."""

S4 = {
 'pcg_pc': ['PC Gamer: When the heck is GTA 6 going to release on PC?', 'https://pcgamer.com/games/grand-theft-auto/gta-6-pc-release-date/'],
 'bb_patch': ['Beebom: GTA 6 patch notes and updates tracker', 'https://beebom.com/gta-6-patch-notes-updates-tracker/'],
 'ps_patch1003': ['Push Square: GTA 6 PS5 Patch 1.003 Out Now, Get All the Details Here', 'https://www.pushsquare.com/news/2026/11/gta-6-ps5-patch-1-003-out-now-get-all-the-details-here'],
 'rs_tu930': ['Rockstar Support: GTAVI Title Update 930.087.001 Notes (PS5 / Xbox Series X|S)', 'https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s'],
 'psls_dec8': ['PlayStation LifeStyle: GTA 6 PS5 Update 1.003.001 Rolling Out, Patch Notes Released', 'https://www.playstationlifestyle.net/2026/12/08/gta-6-ps5-update-december-8-2026-patch-notes'],
 'px_dec8': ['Pure Xbox: GTA 6 Adds New December 8 Update On Xbox, Full Patch Notes Revealed', 'https://www.purexbox.com/news/2026/12/gta-6-adds-new-december-8-update-on-xbox-full-patch-notes-revealed'],
 'tr_80h': ['TechRadar: GTA 6 can take up to 80 hours to beat, Rockstar confirms', 'https://techradar.com/gaming/gta-6-will-be-a-massive-game-and-rockstars-longest-yet-as-the-studio-confirms-it-can-take-up-to-80-hours-to-beat'],
 'gwr_acclaim': ['Guinness World Records: GTA VI beats Ocarina of Time to become the most critically acclaimed game ever', 'https://www.guinnessworldrecords.com/news/2026/12/gta-vi-beats-ocarina-of-time-to-become-the-most-critically-acclaimed-game-ever'],
 'tg_mcflip': ['TheGamer: GTA 6 Is No Longer The Highest-Rated Game Of All Time', 'https://www.thegamer.com/the-legend-of-zelda-ocarina-of-time-overtakes-gta-6-highest-rated-metacritic/'],
 'tpu_rev': ['TechPowerUp: GTA 6 review roundup, 99 on Metacritic and 118 perfect scores', 'https://www.techpowerup.com/354998/gta-6-review-roundup-99-on-metacritic-and-118-perfect-scores'],
 'jj_size': ['Just Jared: GTA 6 download size and storage on PS5 and Xbox', 'https://www.justjared.com/2026/11/17/gta-6-download-size-storage-ps5-xbox-preload/'],
 'out_online': ['Outlook Respawn: GTA 6 online plans remain under wraps ahead of November release', 'https://respawn.outlookindia.com/gaming/gaming-news/gta-6-online-plans-remain-under-wraps-ahead-of-november-release'],
}

G4 = []
def g(slug, mins, src, title, lede, body, **kw):
    d = {'slug': slug, 'cat': 'game', 'mins': mins, 'src': src, 'title': title, 'lede': lede, 'body': body}
    d.update(kw); G4.append(d)

g('gta-6-pc-release-date', 3, ['pcg_pc'],
 {'en': 'GTA 6 PC release date: is there one? What Rockstar has said',
  'es': 'Fecha de GTA 6 en PC: ¿hay una? Lo que ha dicho Rockstar',
  'pt': 'Data de GTA 6 no PC: existe? O que a Rockstar já disse'},
 {'en': 'GTA 6 is out on PS5 and Xbox Series X|S. Here is what is actually known about PC, and what is only a guess.',
  'es': 'GTA 6 ya salió en PS5 y Xbox Series X|S. Esto es lo que realmente se sabe del PC y lo que es solo una suposición.',
  'pt': 'GTA 6 já saiu no PS5 e no Xbox Series X|S. Veja o que realmente se sabe sobre o PC e o que é só palpite.'},
 {'en': """<h2>The short answer</h2><p>There is <strong>no PC release date</strong>. Rockstar has not announced a date or even a window. The console launch on November 19 passed with no PC news, and as of November 20 nothing had changed.</p>
<h2>What is official</h2><p>Take-Two CEO Strauss Zelnick said in May that Rockstar prioritizes console releases. He also estimated that PC can account for roughly 45 to 50 percent of sales for a major Take-Two launch, which is why people expect a PC version eventually.</p>
<h2>What is only a guess</h2><p>PC Gamer's author estimates the PC version will not arrive before November 2027 and could slip to 2028 or later. That is an opinion, not an announcement. For context, the gap between console and PC launch was about 7 months for GTA 4, 19 months for GTA 5 and 12 months for Red Dead Redemption 2.</p>
<h2>What to do now</h2><p>Be careful with any site, video or store listing that claims a PC date or sells a "PC key". Until Rockstar announces it on its own channels, treat it as unconfirmed. We will update this page the day that changes.</p>""",
  'es': """<h2>La respuesta corta</h2><p>No hay <strong>fecha para PC</strong>. Rockstar no ha anunciado una fecha ni siquiera una ventana. El lanzamiento en consolas del 19 de noviembre pasó sin noticias de PC y, al 20 de noviembre, nada había cambiado.</p>
<h2>Qué es oficial</h2><p>El CEO de Take-Two, Strauss Zelnick, dijo en mayo que Rockstar prioriza las consolas. También estimó que el PC puede representar entre el 45 y el 50 por ciento de las ventas de un gran lanzamiento de Take-Two, por eso se espera una versión de PC más adelante.</p>
<h2>Qué es solo una suposición</h2><p>El autor de PC Gamer estima que el PC no llegará antes de noviembre de 2027 y podría ir a 2028 o más. Es una opinión, no un anuncio. Para tener contexto: entre el lanzamiento en consola y en PC pasaron unos 7 meses con GTA 4, 19 meses con GTA 5 y 12 meses con Red Dead Redemption 2.</p>
<h2>Qué hacer ahora</h2><p>Desconfía de cualquier sitio, video o tienda que diga tener fecha de PC o venda una "clave para PC". Hasta que Rockstar lo anuncie en sus canales, es información sin confirmar. Actualizaremos esta página el día que cambie.</p>""",
  'pt': """<h2>A resposta curta</h2><p>Não existe <strong>data para PC</strong>. A Rockstar não anunciou data nem janela. O lançamento nos consoles, em 19 de novembro, passou sem novidades sobre PC e, em 20 de novembro, nada tinha mudado.</p>
<h2>O que é oficial</h2><p>O CEO da Take-Two, Strauss Zelnick, disse em maio que a Rockstar prioriza os consoles. Ele também estimou que o PC pode representar de 45 a 50 por cento das vendas de um grande lançamento da Take-Two, por isso muita gente espera uma versão para PC mais adiante.</p>
<h2>O que é só palpite</h2><p>O autor da PC Gamer estima que o PC não chega antes de novembro de 2027 e pode ficar para 2028 ou depois. É opinião, não anúncio. Para ter noção: entre o lançamento no console e no PC foram cerca de 7 meses no GTA 4, 19 meses no GTA 5 e 12 meses no Red Dead Redemption 2.</p>
<h2>O que fazer agora</h2><p>Desconfie de qualquer site, vídeo ou loja que diga ter data de PC ou venda uma "chave para PC". Até a Rockstar anunciar nos canais dela, é informação não confirmada. Vamos atualizar esta página no dia em que isso mudar.</p>"""},
 upd='2026-11-25')

g('gta-6-patch-notes', 3, ['psls_dec8', 'px_dec8', 'rs_tu930', 'ps_patch1003', 'bb_patch'],
 {'en': 'GTA 6 patch notes: every update so far and what it fixed',
  'es': 'Notas de parche de GTA 6: todas las actualizaciones hasta ahora y qué corrigieron',
  'pt': 'Notas de atualização de GTA 6: todos os patches até agora e o que corrigiram'},
 {'en': 'Five updates since launch week. Here is each version, its size and what Rockstar said it changed.',
  'es': 'Cinco actualizaciones desde la semana de lanzamiento. Aquí va cada versión, su tamaño y lo que Rockstar dijo que cambió.',
  'pt': 'Cinco atualizações desde a semana de lançamento. Veja cada versão, o tamanho e o que a Rockstar disse que mudou.'},
 {'en': """<h2>Latest: 1.003.001 (December 8)</h2><p>PlayStation LifeStyle lists the PS5 version as <strong>1.003.001</strong>, under <strong>1 GB</strong> and rolling out in phases. Pure Xbox puts the Xbox Series X|S download at about <strong>1.77 GB</strong>. The notes are short:</p>
<ul><li>Fixes in three missions: Fully Catered, Power Play and The Cartel Heist</li><li>Autosaves not working as expected</li><li>Heat haze graphics</li><li>Merged or invisible player models</li><li>Getting stuck in Joey's Mod Shop</li><li>Map clipping linked to the phone</li><li>Wanted levels, Store page tiles, distant detail popping in and in-game text in several languages</li></ul>
<h2>1.003.000 (November 30)</h2><p>Rockstar's support notes call it <strong>Title Update 930.087.001</strong> for PS5 and Xbox Series X|S. Push Square lists it as 1.003.000, about <strong>1.18 GB on PS5</strong> and <strong>2.34 GB on Xbox</strong>, rolling out in waves over about six hours. It has the longest official notes so far. Highlights:</p>
<ul><li>Many fixes for issues blocking story progress in every chapter</li><li>Many crash fixes</li><li>Weather getting stuck or changing very fast</li><li>Wrong frame rate on Xbox Series X|S after resuming the game</li><li>Being stuck in first-person view after using the phone</li><li>Time of day stuck in Chapter 2</li><li>Black screens, missing or out-of-sync audio, and "unable to autosave" warnings</li><li>Plus fixes for the Wanted system, NPCs, vehicles, stores, graphics and the UI</li></ul>
<h2>01.002.002 (November 23)</h2><p>Size: about <strong>604 MB on PS5</strong> and <strong>1.6 GB on Xbox Series X|S</strong>. It is the first update with real patch notes. Rockstar says it fixes:</p>
<ul><li>Crashes</li><li>Weather getting stuck for long periods</li><li>Autosave failures</li><li>Phone calls not triggering, including story and mission calls</li><li>Being unable to lose a Wanted Level</li><li>The deadlift bar in the Gym</li><li>Partners not handing over bags for fences</li></ul>
<h2>Earlier updates</h2><ul><li><strong>01.002.001 (November 16):</strong> about 603 MB on PS5 and 1.59 GB on Xbox. No official patch notes.</li><li><strong>01.002.000 (November 13):</strong> about 1.07 GB on both consoles. No official patch notes, and it showed up as "No Title" on PS5.</li></ul>
<h2>Good to know</h2><p>PS5 system software 26.07-14.23.00, released November 17, is not a GTA 6 patch, but it is now required to play GTA 6 on PS5. If the game will not start, update the console first.</p>
<p>We update this page whenever a new version appears with official notes.</p>""",
  'es': """<h2>La última: 1.003.001 (8 de diciembre)</h2><p>PlayStation LifeStyle identifica la versión de PS5 como <strong>1.003.001</strong>, de menos de <strong>1 GB</strong> y distribuida por fases. Pure Xbox calcula la descarga en Xbox Series X|S en unos <strong>1,77 GB</strong>. Las notas son breves:</p>
<ul><li>Arreglos en tres misiones: Fully Catered, Power Play y The Cartel Heist</li><li>Autoguardados que no funcionaban bien</li><li>La distorsión por calor</li><li>Modelos del jugador fusionados o invisibles</li><li>Quedarse atascado en Joey's Mod Shop</li><li>Atravesar el mapa por culpa del teléfono</li><li>Niveles de búsqueda, fichas de la tienda, aparición repentina de detalles lejanos y textos del juego en varios idiomas</li></ul>
<h2>1.003.000 (30 de noviembre)</h2><p>Las notas de soporte de Rockstar la llaman <strong>Title Update 930.087.001</strong> para PS5 y Xbox Series X|S. Push Square la identifica como 1.003.000, con unos <strong>1,18 GB en PS5</strong> y <strong>2,34 GB en Xbox</strong>, distribuida por fases durante unas seis horas. Trae las notas oficiales más largas hasta ahora. Lo más destacado:</p>
<ul><li>Muchos arreglos para fallos que bloqueaban el avance de la historia en todos los capítulos</li><li>Muchos arreglos de cierres inesperados</li><li>El clima que se atascaba o cambiaba muy rápido</li><li>Tasa de fotogramas incorrecta en Xbox Series X|S al reanudar el juego</li><li>Quedarse atrapado en primera persona tras usar el teléfono</li><li>La hora del día atascada en el Capítulo 2</li><li>Pantallas negras, audio ausente o desincronizado y avisos de "no se puede autoguardar"</li><li>Además, arreglos en el sistema de búsqueda, NPC, vehículos, tiendas, gráficos e interfaz</li></ul>
<h2>01.002.002 (23 de noviembre)</h2><p>Tamaño: unos <strong>604 MB en PS5</strong> y <strong>1,6 GB en Xbox Series X|S</strong>. Es la primera con notas de parche reales. Rockstar dice que corrige:</p>
<ul><li>Cierres inesperados</li><li>El clima atascado durante mucho tiempo</li><li>Fallos del autoguardado</li><li>Llamadas que no se activaban, incluidas las de historia y misiones</li><li>No poder perder el nivel de búsqueda</li><li>La barra de peso muerto del gimnasio</li><li>Socios que no entregaban las bolsas en las ventas a receptadores</li></ul>
<h2>Actualizaciones anteriores</h2><ul><li><strong>01.002.001 (16 de noviembre):</strong> unos 603 MB en PS5 y 1,59 GB en Xbox. Sin notas oficiales.</li><li><strong>01.002.000 (13 de noviembre):</strong> unos 1,07 GB en ambas consolas. Sin notas oficiales; en PS5 apareció como "No Title".</li></ul>
<h2>Conviene saber</h2><p>El software de sistema de PS5 26.07-14.23.00, del 17 de noviembre, no es un parche de GTA 6, pero ahora es obligatorio para jugar GTA 6 en PS5. Si el juego no abre, actualiza primero la consola.</p>
<p>Actualizamos esta página cuando aparezca una versión nueva con notas oficiales.</p>""",
  'pt': """<h2>A mais recente: 1.003.001 (8 de dezembro)</h2><p>O PlayStation LifeStyle identifica a versão de PS5 como <strong>1.003.001</strong>, com menos de <strong>1 GB</strong> e liberada em etapas. O Pure Xbox calcula o download no Xbox Series X|S em cerca de <strong>1,77 GB</strong>. As notas são curtas:</p>
<ul><li>Correções em três missões: Fully Catered, Power Play e The Cartel Heist</li><li>Salvamento automático que não funcionava como deveria</li><li>Distorção de calor</li><li>Modelos do jogador fundidos ou invisíveis</li><li>Ficar preso na Joey's Mod Shop</li><li>Atravessar o mapa por causa do celular</li><li>Níveis de procurado, blocos da loja, surgimento repentino de detalhes distantes e textos do jogo em vários idiomas</li></ul>
<h2>1.003.000 (30 de novembro)</h2><p>As notas de suporte da Rockstar a chamam de <strong>Title Update 930.087.001</strong> para PS5 e Xbox Series X|S. O Push Square a identifica como 1.003.000, com cerca de <strong>1,18 GB no PS5</strong> e <strong>2,34 GB no Xbox</strong>, liberada em etapas ao longo de umas seis horas. Tem as notas oficiais mais longas até agora. Destaques:</p>
<ul><li>Várias correções para problemas que travavam o avanço da história em todos os capítulos</li><li>Várias correções de travamentos</li><li>Clima que ficava preso ou mudava rápido demais</li><li>Taxa de quadros errada no Xbox Series X|S ao retomar o jogo</li><li>Ficar preso na visão em primeira pessoa depois de usar o celular</li><li>Hora do dia presa no Capítulo 2</li><li>Telas pretas, áudio ausente ou fora de sincronia e avisos de "não foi possível salvar"</li><li>Além de correções no sistema de procurado, NPCs, veículos, lojas, gráficos e interface</li></ul>
<h2>01.002.002 (23 de novembro)</h2><p>Tamanho: cerca de <strong>604 MB no PS5</strong> e <strong>1,6 GB no Xbox Series X|S</strong>. É a primeira com notas de atualização de verdade. A Rockstar diz que corrige:</p>
<ul><li>Travamentos</li><li>Clima preso por muito tempo</li><li>Falhas no salvamento automático</li><li>Ligações que não tocavam, incluindo as da história e das missões</li><li>Não conseguir perder o nível de procurado</li><li>A barra do levantamento terra na academia</li><li>Parceiros que não entregavam as sacolas nas vendas para receptadores</li></ul>
<h2>Atualizações anteriores</h2><ul><li><strong>01.002.001 (16 de novembro):</strong> cerca de 603 MB no PS5 e 1,59 GB no Xbox. Sem notas oficiais.</li><li><strong>01.002.000 (13 de novembro):</strong> cerca de 1,07 GB nos dois consoles. Sem notas oficiais; no PS5 apareceu como "No Title".</li></ul>
<h2>Bom saber</h2><p>O software de sistema do PS5 26.07-14.23.00, de 17 de novembro, não é patch do GTA 6, mas agora é obrigatório para jogar GTA 6 no PS5. Se o jogo não abrir, atualize o console primeiro.</p>
<p>Atualizamos esta página sempre que sair uma versão nova com notas oficiais.</p>"""},
 upd='2026-12-08')

g('how-long-to-beat-gta-6', 3, ['tr_80h'],
 {'en': 'How long is GTA 6? Story length and what Rockstar said',
  'es': '¿Cuánto dura GTA 6? Duración de la historia y lo que dijo Rockstar',
  'pt': 'Quanto tempo dura GTA 6? Duração da história e o que a Rockstar disse'},
 {'en': 'Rockstar North\'s own number is 80 hours. Here is what that includes, and what is just an estimate.',
  'es': 'El número de Rockstar North es 80 horas. Esto es lo que incluye y lo que es solo una estimación.',
  'pt': 'O número da própria Rockstar North é 80 horas. Veja o que ele inclui e o que é só estimativa.'},
 {'en': """<h2>The official number</h2><p>Rob Nelson, head of development and co-studio head at Rockstar North, told the New York Times that his own playthrough took <strong>80 hours</strong>. That covers the main story plus some optional goals that affect the story.</p>
<h2>How it compares</h2><p>TechRadar puts GTA 5's story at about 30 hours and Red Dead Redemption 2's at up to 60, which would make GTA 6 Rockstar's longest campaign.</p>
<h2>What is an estimate</h2><p>TechRadar says that with open-world exploration and side missions the total could pass 100 hours. That is the outlet's guess, not Rockstar's. Your time will depend on how much you explore, so treat 80 hours as one developer's pace, not a rule.</p>""",
  'es': """<h2>El número oficial</h2><p>Rob Nelson, jefe de desarrollo y co-jefe del estudio en Rockstar North, dijo al New York Times que su propia partida duró <strong>80 horas</strong>. Incluye la historia principal y algunos objetivos opcionales que afectan a la historia.</p>
<h2>Cómo se compara</h2><p>TechRadar sitúa la historia de GTA 5 en unas 30 horas y la de Red Dead Redemption 2 en hasta 60, lo que haría de GTA 6 la campaña más larga de Rockstar.</p>
<h2>Qué es una estimación</h2><p>TechRadar dice que con la exploración del mundo abierto y las misiones secundarias el total podría pasar de 100 horas. Es suposición del medio, no de Rockstar. Tu tiempo dependerá de cuánto explores, así que toma las 80 horas como el ritmo de un desarrollador, no como regla.</p>""",
  'pt': """<h2>O número oficial</h2><p>Rob Nelson, chefe de desenvolvimento e co-chefe do estúdio na Rockstar North, contou ao New York Times que a própria partida dele durou <strong>80 horas</strong>. Isso inclui a história principal e alguns objetivos opcionais que afetam a história.</p>
<h2>Como se compara</h2><p>A TechRadar coloca a história do GTA 5 em cerca de 30 horas e a do Red Dead Redemption 2 em até 60, o que faria de GTA 6 a campanha mais longa da Rockstar.</p>
<h2>O que é estimativa</h2><p>A TechRadar diz que, com exploração do mundo aberto e missões secundárias, o total pode passar de 100 horas. É palpite do veículo, não da Rockstar. Seu tempo vai depender de quanto você explora, então trate as 80 horas como o ritmo de um desenvolvedor, não como regra.</p>"""},
 upd='2026-11-25')

g('gta-6-review-scores', 3, ['tpu_rev', 'gwr_acclaim', 'tg_mcflip'],
 {'en': 'GTA 6 review scores: 99 on Metacritic, and the lowest score',
  'es': 'Notas de GTA 6: 99 en Metacritic y la nota más baja',
  'pt': 'Notas de GTA 6: 99 no Metacritic e a nota mais baixa'},
 {'en': 'GTA 6 tied the best Metacritic score ever. Here are the numbers, the perfect scores and the lowest review.',
  'es': 'GTA 6 igualó la mejor nota de la historia en Metacritic. Aquí están los números, los 10 perfectos y la reseña más baja.',
  'pt': 'GTA 6 igualou a melhor nota da história no Metacritic. Veja os números, as notas máximas e a análise mais baixa.'},
 {'en': """<h2>The numbers</h2><ul><li><strong>PS5: 99 on Metacritic</strong>, from 147 critic reviews, with 118 perfect scores. At the time of the roundup there were no mixed or negative reviews.</li><li><strong>Xbox Series X|S: 99</strong>, but from only 14 reviews.</li></ul><p>That ties <em>Ocarina of Time</em> and sits above GTA 4, which scored 98. Full marks came from outlets including IGN, GameSpot and Eurogamer.</p>
<h2>A Guinness World Record</h2><p>On December 1, Guinness World Records named GTA VI the <strong>most critically acclaimed videogame ever</strong>, taking the title from <em>Ocarina of Time</em>. Guinness cites its 99 on Metacritic, now from <strong>163 PS5 reviews</strong> and 14 on Xbox Series X.</p>
<h2>Back to No. 2 on Metacritic's list</h2><p>On December 5, TheGamer reported that <em>Ocarina of Time</em> is back in first place on Metacritic's all-time ranking, with GTA 6 now second. Both games still show a <strong>99</strong>, so the score itself did not drop. Metacritic has not explained the change.</p>
<h2>The lower scores</h2><p>The lowest was <strong>80 from ScreenHub</strong>, whose reviewer said the game drags on for quite a bit before it finally lets loose. Other scores below perfect included GameStar (97), Wccftech (96), and the New York Times and IGN Japan (90).</p>
<h2>Platforms</h2><p>The scores are for PS5 and Xbox Series X|S. There is no PC version yet, see our PC release date guide.</p>""",
  'es': """<h2>Los números</h2><ul><li><strong>PS5: 99 en Metacritic</strong>, con 147 reseñas de la crítica y 118 notas perfectas. Cuando se hizo el resumen no había reseñas mixtas ni negativas.</li><li><strong>Xbox Series X|S: 99</strong>, pero con solo 14 reseñas.</li></ul><p>Eso iguala a <em>Ocarina of Time</em> y supera a GTA 4, que tuvo 98. Medios como IGN, GameSpot y Eurogamer dieron la nota máxima.</p>
<h2>Un récord Guinness</h2><p>El 1 de diciembre, Guinness World Records nombró a GTA VI el <strong>videojuego más aclamado por la crítica de la historia</strong>, quitándole el título a <em>Ocarina of Time</em>. Guinness cita su 99 en Metacritic, ahora con <strong>163 reseñas en PS5</strong> y 14 en Xbox Series X.</p>
<h2>De vuelta al n.º 2 en Metacritic</h2><p>El 5 de diciembre, TheGamer informó de que <em>Ocarina of Time</em> ha vuelto al primer puesto de la clasificación histórica de Metacritic y GTA 6 queda segundo. Los dos siguen mostrando un <strong>99</strong>, así que la nota no ha bajado. Metacritic no ha explicado el cambio.</p>
<h2>Las notas más bajas</h2><p>La más baja fue <strong>80 de ScreenHub</strong>, cuyo reseñista dijo que el juego se alarga bastante antes de soltarse por fin. Otras notas por debajo del máximo: GameStar (97), Wccftech (96), y el New York Times e IGN Japón (90).</p>
<h2>Plataformas</h2><p>Las notas son de PS5 y Xbox Series X|S. Todavía no hay versión de PC; mira nuestra guía de la fecha en PC.</p>""",
  'pt': """<h2>Os números</h2><ul><li><strong>PS5: 99 no Metacritic</strong>, com 147 análises da crítica e 118 notas máximas. Na época do resumo não havia análises mistas nem negativas.</li><li><strong>Xbox Series X|S: 99</strong>, mas com apenas 14 análises.</li></ul><p>Isso empata com <em>Ocarina of Time</em> e fica acima de GTA 4, que teve 98. Veículos como IGN, GameSpot e Eurogamer deram nota máxima.</p>
<h2>Um recorde no Guinness</h2><p>Em 1º de dezembro, o Guinness World Records apontou GTA VI como o <strong>videogame mais aclamado pela crítica de todos os tempos</strong>, tirando o título de <em>Ocarina of Time</em>. O Guinness cita a nota 99 no Metacritic, agora com <strong>163 análises no PS5</strong> e 14 no Xbox Series X.</p>
<h2>De volta ao 2º lugar no Metacritic</h2><p>Em 5 de dezembro, o TheGamer informou que <em>Ocarina of Time</em> voltou ao primeiro lugar do ranking histórico do Metacritic, com GTA 6 agora em segundo. Os dois continuam exibindo <strong>99</strong>, então a nota em si não caiu. O Metacritic não explicou a mudança.</p>
<h2>As notas mais baixas</h2><p>A mais baixa foi <strong>80, do ScreenHub</strong>, cujo analista disse que o jogo demora bastante até finalmente se soltar. Outras notas abaixo do máximo: GameStar (97), Wccftech (96), e o New York Times e a IGN Japão (90).</p>
<h2>Plataformas</h2><p>As notas são de PS5 e Xbox Series X|S. Ainda não há versão para PC; veja nosso guia da data no PC.</p>"""},
 upd='2026-12-06')

g('gta-6-file-size', 3, ['jj_size'],
 {'en': 'GTA 6 file size: how much space you need on PS5 and Xbox',
  'es': 'Tamaño de GTA 6: cuánto espacio necesitas en PS5 y Xbox',
  'pt': 'Tamanho de GTA 6: quanto espaço você precisa no PS5 e no Xbox'},
 {'en': 'Rockstar says up to 212 GB. Here is what to clear, how preload worked and why updates matter.',
  'es': 'Rockstar dice hasta 212 GB. Esto es lo que debes liberar, cómo funcionó la precarga y por qué importan las actualizaciones.',
  'pt': 'A Rockstar fala em até 212 GB. Veja o que liberar, como funcionou o pré-carregamento e por que as atualizações importam.'},
 {'en': """<h2>How much space</h2><p>Rockstar says GTA 6 needs <strong>up to 212 GB</strong>, depending on the console. PlayStation tells PS5 owners to clear <strong>at least 212 GB</strong> before downloading. Reported download sizes are sometimes a bit smaller, but Rockstar has not published a separate final size for each console model.</p>
<h2>Updates need room too</h2><p>Future updates may need more space, and each patch also needs temporary room while it installs. Leave extra free space beyond the base number. See our patch notes guide for the sizes of the updates so far.</p>
<h2>Preload</h2><p>Digital pre-orders could download the game starting November 10 on PS5 and Xbox Series X|S. The game stayed locked until the November 19 release.</p>
<h2>Physical copies</h2><p>Boxes sold in stores include a download code rather than a disc, so you still need the full download. See the editions guide.</p>""",
  'es': """<h2>Cuánto espacio</h2><p>Rockstar dice que GTA 6 necesita <strong>hasta 212 GB</strong>, según la consola. PlayStation recomienda a los dueños de PS5 liberar <strong>al menos 212 GB</strong> antes de descargar. Los tamaños de descarga reportados a veces son algo menores, pero Rockstar no publicó un tamaño final por modelo de consola.</p>
<h2>Las actualizaciones también ocupan</h2><p>Las próximas actualizaciones pueden necesitar más espacio, y cada parche necesita espacio temporal al instalarse. Deja espacio libre extra además del número base. Mira nuestra guía de notas de parche para ver el tamaño de las actualizaciones hasta ahora.</p>
<h2>Precarga</h2><p>Las reservas digitales pudieron descargar el juego desde el 10 de noviembre en PS5 y Xbox Series X|S. El juego siguió bloqueado hasta el lanzamiento del 19 de noviembre.</p>
<h2>Copias físicas</h2><p>Las cajas de las tiendas traen un código de descarga y no un disco, así que igual necesitas la descarga completa. Mira la guía de ediciones.</p>""",
  'pt': """<h2>Quanto espaço</h2><p>A Rockstar diz que GTA 6 precisa de <strong>até 212 GB</strong>, dependendo do console. A PlayStation orienta quem tem PS5 a liberar <strong>pelo menos 212 GB</strong> antes de baixar. Os tamanhos de download reportados às vezes são um pouco menores, mas a Rockstar não publicou um tamanho final para cada modelo de console.</p>
<h2>As atualizações também ocupam espaço</h2><p>As próximas atualizações podem precisar de mais espaço, e cada patch também precisa de espaço temporário durante a instalação. Deixe espaço livre extra além do número base. Veja nosso guia de notas de atualização para o tamanho dos patches até agora.</p>
<h2>Pré-carregamento</h2><p>Quem comprou digital antecipado pôde baixar o jogo a partir de 10 de novembro no PS5 e no Xbox Series X|S. O jogo ficou bloqueado até o lançamento de 19 de novembro.</p>
<h2>Cópias físicas</h2><p>As caixas das lojas trazem um código de download e não um disco, então você ainda precisa do download completo. Veja o guia de edições.</p>"""},
 upd='2026-11-25')

g('gta-online-gta-6', 3, ['out_online'],
 {'en': 'GTA 6 multiplayer: is there a GTA Online 2? What is confirmed',
  'es': 'Multijugador de GTA 6: ¿hay GTA Online 2? Qué está confirmado',
  'pt': 'Multiplayer de GTA 6: existe GTA Online 2? O que está confirmado'},
 {'en': 'Rockstar has not announced online for GTA 6. Here is the line between what is official and what is reporting.',
  'es': 'Rockstar no ha anunciado online para GTA 6. Aquí está la línea entre lo oficial y lo que son informes.',
  'pt': 'A Rockstar não anunciou online para GTA 6. Veja a linha entre o que é oficial e o que é reportagem.'},
 {'en': """<h2>What is official</h2><ul><li>Rockstar has <strong>not announced</strong> a release date, pricing or other details for a GTA 6 multiplayer mode.</li><li>Take-Two CEO Strauss Zelnick said the company expects to keep supporting the current <strong>GTA Online</strong> after GTA 6 launches, and does not expect its update cadence to change materially.</li></ul>
<h2>What is reporting, not a statement</h2><p>Bloomberg's Jason Schreier has reported that Rockstar is not planning to talk about the new GTA Online anytime soon. That is a journalist's account, not a company statement. Launch timing, business model and bundling are all speculation, and there is no evidence the new online mode will use a dedicated-server model like FiveM.</p>
<h2>What it means for you</h2><p>Right now GTA 6 is a story-first launch. If you play GTA Online today, it keeps running. We will update this page when Rockstar announces anything.</p>""",
  'es': """<h2>Qué es oficial</h2><ul><li>Rockstar <strong>no ha anunciado</strong> fecha, precio ni otros detalles de un modo multijugador de GTA 6.</li><li>El CEO de Take-Two, Strauss Zelnick, dijo que la empresa espera seguir dando soporte al <strong>GTA Online</strong> actual después del lanzamiento de GTA 6 y no espera que cambie mucho su ritmo de actualizaciones.</li></ul>
<h2>Qué son informes, no declaraciones</h2><p>Jason Schreier, de Bloomberg, informó de que Rockstar no planea hablar del nuevo GTA Online en el corto plazo. Es el relato de un periodista, no una declaración de la empresa. El momento de lanzamiento, el modelo de negocio y los paquetes son especulación, y no hay evidencia de que el nuevo modo online use servidores dedicados como FiveM.</p>
<h2>Qué significa para ti</h2><p>Por ahora GTA 6 es un lanzamiento centrado en la historia. Si juegas GTA Online hoy, sigue funcionando. Actualizaremos esta página cuando Rockstar anuncie algo.</p>""",
  'pt': """<h2>O que é oficial</h2><ul><li>A Rockstar <strong>não anunciou</strong> data, preço nem outros detalhes de um modo multiplayer de GTA 6.</li><li>O CEO da Take-Two, Strauss Zelnick, disse que a empresa espera continuar dando suporte ao <strong>GTA Online</strong> atual depois do lançamento de GTA 6 e não espera mudança relevante no ritmo de atualizações.</li></ul>
<h2>O que é reportagem, não declaração</h2><p>Jason Schreier, da Bloomberg, relatou que a Rockstar não pretende falar do novo GTA Online tão cedo. É o relato de um jornalista, não uma declaração da empresa. Momento de lançamento, modelo de negócio e pacotes são especulação, e não há evidência de que o novo modo online use servidores dedicados como o FiveM.</p>
<h2>O que isso significa para você</h2><p>Por enquanto GTA 6 é um lançamento focado na história. Se você joga GTA Online hoje, ele continua funcionando. Vamos atualizar esta página quando a Rockstar anunciar algo.</p>"""},
 upd='2026-11-25')


# ---- Safe codes guide (cross-checked Dec 8, 2026: KeenGamer, GTA Playbook, ConquestCapped) ----
S4.update({
 'kg_safes': ['KeenGamer: GTA 6 all safe codes and locations', 'https://www.keengamer.com/articles/guides/gta-6-all-safe-codes-and-locations/'],
 'gp_safes': ['GTA Playbook: All GTA 6 safe codes', 'https://gtaplaybook.com/gta6/answers/safe-codes/'],
 'cc_safes': ['ConquestCapped: GTA 6 safe and door codes', 'https://conquestcapped.com/guides/gta-6/safe-codes/'],
})
# (place, area, code, extra) - only codes that appear in at least two of the three sources
_SAFES_PORT = [('Kingpin Bowling', 'Port Gellhorn', '0300'), ('La Cascara Motel', 'Port Gellhorn', '6969'), ('Brooks Boatworks', 'Port Gellhorn', '6823')]
_SAFES_FIXED = [
 ('Sunrise RV Park (dock warehouse)', '6769'), ('Nova Auto Junkyard (M7 garage)', '7777'), ('Farm Fix Meth Lab', '2121'),
 ('Palmer Fishing Warehouse, Bobcat Key', '1886'), ('Watson Bay Safehouse', '1819'), ('Janjak’s Garage, La Perle', '4444'),
 ('Sneaker trade, La Perle', '4124'), ('Casa Guardia, Little Cuba', '1965'), ('Saber Shipping Yard office, Little Cuba', '8046'),
 ('Saber Shipping Facility, Balsero', '1122'), ('Leonida Carrier Warehouse, Balsero', '9256'),
 ('Thirsty Wolf biker hideout', '1982'), ('Marbelle Hotel, Crosstown', '955214'), ('Cottonmouth Lake trailer, Grassrivers', '44017'),
 ('Abandoned laundromat (wall safe)', '62412'),
]
def _li(items):
    return '<ul>' + ''.join('<li><strong>%s</strong>: <code>%s</code></li>' % (p, c) for p, c in items) + '</ul>'
_P = _li([('%s (%s)' % (a, b), c) for a, b, c in _SAFES_PORT])
_F = _li(_SAFES_FIXED)
_I = _li([('Black Eagle Warehouse, Balsero: door', '789987'), ('Black Eagle Warehouse: safe', '031462'), ('Pelican Valley research outpost: computer password', 'CLEAVES'), ('Outpost safe', '0072'), ('Outpost boathouse door', '0212'), ('Sharktooth Island bunker: door', '010317'), ('Sharktooth Island bunker: safe', '2975')])
_M = _li([('Afternoon Delight, Delights Cabaret (Frankie’s office)', '2008'), ('The Last Mile, Sundown Private Airfield', '3718'), ('Yasmani job: Casa de Empeño', '1680'), ('Yasmani job: Richardson Jewelry & Diamonds', '6815'), ('Yasmani job: Donovan Banks & Co.', '0104')])
_I_es = _I.replace('door', 'puerta').replace('safe', 'caja fuerte').replace('computer password', 'contraseña del ordenador').replace('research outpost', 'puesto de investigación').replace('boathouse', 'cobertizo del embarcadero').replace('bunker', 'búnker')
_I_pt = _I.replace('door', 'porta').replace('safe', 'cofre').replace('computer password', 'senha do computador').replace('research outpost', 'posto de pesquisa').replace('boathouse', 'galpão do cais').replace('bunker', 'bunker')
_M_es = _M.replace('Yasmani job', 'Trabajo de Yasmani').replace('(Frankie’s office)', '(oficina de Frankie)')
_M_pt = _M.replace('Yasmani job', 'Trabalho do Yasmani').replace('(Frankie’s office)', '(escritório do Frankie)')

g('gta-6-safe-codes', 6, ['kg_safes', 'gp_safes', 'cc_safes'],
 {'en': 'GTA 6 safe codes: fixed codes, locations and the ones that change',
  'es': 'Códigos de cajas fuertes de GTA 6: fijos, ubicaciones y los que cambian',
  'pt': 'Códigos de cofres do GTA 6: fixos, locais e os que mudam'},
 {'en': 'A cross-checked list of the GTA 6 safe and door codes that stay the same in every save, plus the ones that are random or still disputed.',
  'es': 'Lista contrastada de los códigos de cajas fuertes y puertas de GTA 6 que no cambian entre partidas, y los que son aleatorios o están en disputa.',
  'pt': 'Uma lista conferida dos códigos de cofres e portas do GTA 6 que não mudam entre jogos, mais os aleatórios e os ainda em disputa.'},
 {'en': """<p>Safes are one of the easiest ways to pick up cash, weapons, cars and collectibles in Leonida, and players are still mapping them. We compared three community guides and list below only the codes that at least two of them agree on. Where they disagree, we say so. Codes can be updated by patches, so if one fails, check the clue in the room first.</p>
<h2>Port Gellhorn hideouts</h2><p>These three share a clue: a wall map in the Brooks Boatworks area points to the others. One guide notes the Kingpin safe also opens with sticky bombs.</p>""" + _P + """<h2>Other fixed safes</h2><p>These codes stay the same between playthroughs according to the guides. Many have a clue nearby, such as a note, a PC email or a number painted near the safe.</p>""" + _F + """<h2>Doors, passwords and multi-step spots</h2>""" + _I + """<p>At the Pelican Valley outpost the sources agree the loot includes the Crabshack VF5 SMG. At Marbelle Hotel they report cash and a watch.</p>
<h2>Mission and job codes</h2><p>These appear during story missions or Yasmani's jewelry jobs, so they only matter while the job is active.</p>""" + _M + """<h2>Codes that change</h2><p>Convenience stores, liquor stores, pawn shops, jewelry stores and banks, including the Fleeca banks, use random codes. The usual tricks are reading a note or screen in the back room, threatening staff, or blasting the door with a sticky bomb. Do not rely on a code list for these.</p>
<h2>The Belpoint yacht: disputed</h2><p>A wrecked yacht near Belpoint Island has a safe. KeenGamer lists the code as <code>731997</code>, saying it is behind a painting inside the wreck, and mentions <code>4242</code> as an unconfirmed alternative. ConquestCapped lists only <code>4242</code> and marks it unconfirmed, and GTA Playbook has no entry. Try <code>731997</code> first; if it fails, try <code>4242</code> and check the painting in the wreck. We will update this when it is settled.</p>
<h2>About this list</h2><p>Rockstar has not published safe codes. This list is based on community reports, so expect corrections. If a code works or fails for you, tell us on the contact page.</p>""",
  'es': """<p>Las cajas fuertes son una de las formas más fáciles de conseguir dinero, armas, coches y coleccionables en Leonida, y los jugadores todavía las están catalogando. Comparamos tres guías de la comunidad y aquí solo listamos los códigos en los que coinciden al menos dos. Donde discrepan, lo decimos. Los parches pueden cambiar los códigos, así que si uno falla, revisa antes la pista de la sala.</p>
<h2>Escondites de Port Gellhorn</h2><p>Estos tres comparten pista: un mapa en la pared de la zona de Brooks Boatworks señala los otros. Una guía indica que la caja de Kingpin también se abre con bombas lapa.</p>""" + _P + """<h2>Otras cajas fijas</h2><p>Según las guías, estos códigos son iguales en todas las partidas. Muchas tienen una pista cerca, como una nota, un correo en un ordenador o un número pintado junto a la caja.</p>""" + _F + """<h2>Puertas, contraseñas y lugares de varios pasos</h2>""" + _I_es + """<p>En el puesto de Pelican Valley las fuentes coinciden en que el botín incluye el subfusil Crabshack VF5. En el Marbelle Hotel hablan de dinero y un reloj.</p>
<h2>Códigos de misiones y trabajos</h2><p>Aparecen durante misiones de la historia o los trabajos de joyería de Yasmani, así que solo importan mientras el trabajo está activo.</p>""" + _M_es + """<h2>Códigos que cambian</h2><p>Las tiendas de conveniencia, licorerías, casas de empeño, joyerías y bancos, incluidos los bancos Fleeca, usan códigos aleatorios. Los trucos habituales son leer una nota o pantalla en la trastienda, amenazar al personal o volar la puerta con una bomba lapa. Para estos no sirve una lista de códigos.</p>
<h2>El yate de Belpoint: en disputa</h2><p>Un yate naufragado cerca de Belpoint Island tiene una caja fuerte. KeenGamer da el código <code>731997</code>, que según dicen está detrás de un cuadro dentro del naufragio, y menciona <code>4242</code> como alternativa sin confirmar. ConquestCapped solo lista <code>4242</code> y lo marca sin confirmar, y GTA Playbook no lo incluye. Prueba primero <code>731997</code>; si falla, prueba <code>4242</code> y revisa el cuadro del naufragio. Lo actualizaremos cuando se aclare.</p>
<h2>Sobre esta lista</h2><p>Rockstar no ha publicado códigos de cajas fuertes. Esta lista se basa en informes de la comunidad, así que esperamos correcciones. Si un código te funciona o falla, cuéntanoslo en la página de contacto.</p>""",
  'pt': """<p>Os cofres são uma das formas mais fáceis de conseguir dinheiro, armas, carros e colecionáveis em Leonida, e os jogadores ainda estão mapeando todos. Comparamos três guias da comunidade e listamos aqui só os códigos em que pelo menos dois concordam. Onde discordam, avisamos. Patches podem mudar códigos, então se um falhar, confira antes a pista na sala.</p>
<h2>Esconderijos de Port Gellhorn</h2><p>Esses três compartilham a pista: um mapa na parede da área da Brooks Boatworks aponta para os outros. Um guia diz que o cofre do Kingpin também abre com bombas adesivas.</p>""" + _P + """<h2>Outros cofres fixos</h2><p>Segundo os guias, esses códigos são iguais em todos os jogos. Vários têm uma pista por perto, como um bilhete, um e-mail em um PC ou um número pintado perto do cofre.</p>""" + _F + """<h2>Portas, senhas e lugares de vários passos</h2>""" + _I_pt + """<p>No posto de Pelican Valley as fontes concordam que o saque inclui a submetralhadora Crabshack VF5. No Marbelle Hotel falam em dinheiro e um relógio.</p>
<h2>Códigos de missões e trabalhos</h2><p>Aparecem durante missões da história ou nos trabalhos de joalheria do Yasmani, então só importam enquanto o trabalho está ativo.</p>""" + _M_pt + """<h2>Códigos que mudam</h2><p>Lojas de conveniência, lojas de bebidas, casas de penhor, joalherias e bancos, inclusive os bancos Fleeca, usam códigos aleatórios. Os truques mais comuns são ler um bilhete ou tela na sala dos fundos, ameaçar os funcionários ou explodir a porta com uma bomba adesiva. Para esses, lista de códigos não ajuda.</p>
<h2>O iate de Belpoint: em disputa</h2><p>Um iate naufragado perto de Belpoint Island tem um cofre. O KeenGamer lista o código <code>731997</code>, que segundo ele fica atrás de um quadro dentro do naufrágio, e cita <code>4242</code> como alternativa não confirmada. O ConquestCapped lista só <code>4242</code> e marca como não confirmado, e o GTA Playbook não tem entrada. Tente primeiro <code>731997</code>; se falhar, tente <code>4242</code> e confira o quadro no naufrágio. Vamos atualizar quando isso for resolvido.</p>
<h2>Sobre esta lista</h2><p>A Rockstar não publicou códigos de cofres. Esta lista se baseia em relatos da comunidade, então esperamos correções. Se um código funcionar ou falhar para você, conte pela página de contato.</p>"""},
 upd='2026-12-08')
