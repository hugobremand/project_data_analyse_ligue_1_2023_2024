<script setup lang="ts">
import { computed, ref } from 'vue'

const activeSection = ref('constat')
const navItems = [
  { id: 'constat', label: 'Le constat clé' },
  { id: 'attaque', label: 'Attaque' },
  { id: 'defense', label: 'Défense' },
  { id: 'domicile', label: 'Domicile / extérieur' },
  { id: 'dynamique', label: 'Dynamique' },
  { id: 'methode', label: 'Méthodologie' },
]

const matchPoints = [3, 3, 0, 1, 3, 3, 1, 1, 0, 0, 0, 3, 3, 1, 3, 3, 3, 3, 1, 1, 1, 3, 3, 3, 0, 1, 3, 3, 0, 0, 3, 1, 1, 3]
const matchLabels = [
  '13 août', '20 août', '26 août', '2 sept.', '17 sept.', '23 sept.', '1 oct.', '8 oct.', '22 oct.', '29 oct.', '5 nov.', '26 nov.', '3 déc.', '7 déc.', '10 déc.', '17 déc.', '20 déc.', '14 janv.', '28 janv.', '4 févr.', '11 févr.', '18 févr.', '24 févr.', '3 mars', '9 mars', '17 mars', '31 mars', '7 avr.', '14 avr.', '21 avr.', '28 avr.', '4 mai', '10 mai', '19 mai'
]
const rolling = computed(() => matchPoints.map((_, index) => {
  if (index < 4) return null
  const total = matchPoints.slice(index - 4, index + 1).reduce((sum, value) => sum + value, 0)
  return total / 5
}))
const rollingPoints = computed(() => rolling.value.flatMap((value, index) =>
  value === null ? [] : [{ x: chartX(index), y: chartY(value), index }]
))
const rollingPath = computed(() => rollingPoints.value.map(point => `${point.x},${point.y}`).join(' '))
const seasonAverage = 61 / 34
const chartX = (index: number) => 38 + (index * 724) / 33
const chartY = (value: number) => 175 - (value / 3) * 145
const barsHomeAway = [
  { label: 'Buts / match', home: 1.47, away: 1.65, max: 2.0, unit: '' },
  { label: 'Tirs / match', home: 15.76, away: 12.59, max: 18, unit: '' },
  { label: 'Tirs cadrés / match', home: 5.18, away: 5.00, max: 7, unit: '' },
  { label: 'Précision des tirs', home: 32.84, away: 39.72, max: 50, unit: '%' },
]
const format = (value: number) => value.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })

function scrollTo(id: string) {
  activeSection.value = id
  document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}
</script>

<template>
  <div class="site-shell">
    <header class="topbar">
      <a class="brand" href="#top" aria-label="Retour en haut">
        <span class="brand-mark">SB</span>
        <span class="brand-copy"><strong>DATA / FOOTBALL</strong><small>Étude de performance</small></span>
      </a>
      <nav class="desktop-nav" aria-label="Navigation principale">
        <button v-for="item in navItems" :key="item.id" :class="{ active: activeSection === item.id }" @click="scrollTo(item.id)">{{ item.label }}</button>
      </nav>
      <a class="top-cta" href="#methode">Lire l'étude <span>↗</span></a>
    </header>

    <main id="top">
      <section class="hero">
        <div class="hero-grid">
          <div class="hero-copy">
            <div class="eyebrow light"><span class="live-dot"></span> LIGUE 1 · SAISON 2023—2024</div>
            <p class="hero-kicker">Étude de performance · Stade Brestois 29</p>
            <h1>Une saison<br /><em>à part.</em></h1>
            <p class="hero-lead">Comment Brest a-t-il construit sa troisième place ? Une analyse des résultats, de l'efficacité offensive, de la solidité défensive et de la régularité face aux adversaires.</p>
            <div class="hero-actions">
              <a class="button button-primary" href="#constat">Découvrir les résultats <span>↓</span></a>
              <a class="text-link light-link" href="#methode">Comprendre la méthode</a>
            </div>
          </div>
          <div class="hero-visual" aria-label="Bilan de la saison du Stade Brestois">
            <div class="pitch-lines"><span></span><i></i><b></b></div>
            <div class="hero-score-card">
              <div class="score-top"><span>CLASSEMENT FINAL</span><span>2023 / 24</span></div>
              <div class="rank-line"><strong>03</strong><span>e</span></div>
              <div class="score-rule"></div>
              <div class="score-bottom"><div><strong>61</strong><small>POINTS</small></div><div><strong>+19</strong><small>DIFF. DE BUTS</small></div></div>
              <div class="score-foot"><span class="club-dot"></span> STADE BRESTOIS 29</div>
            </div>
            <div class="hero-note"><span>LE FIL ROUGE</span><strong>La régularité<br />contre les autres.</strong></div>
          </div>
        </div>
        <div class="hero-footer"><span>UNE ANALYSE FONDÉE SUR 306 RENCONTRES</span><span>FRANCE · FOOTBALL · DATA ANALYSIS</span></div>
      </section>

      <section class="intro section-wrap" id="constat">
        <div class="section-label"><span>01</span> LE CONSTAT CLÉ</div>
        <div class="intro-grid">
          <div>
            <h2>La troisième place s'est construite <em>dans la régularité.</em></h2>
            <p class="section-lead">Brest n'a pas dominé tous les indicateurs du championnat. Son fait marquant est ailleurs : l'équipe a pris presque tous les points attendus face aux formations classées derrière elle.</p>
          </div>
          <div class="intro-aside"><span class="aside-number">51<span>/66</span></span><p>points pris contre les onze équipes classées de la 8e à la 18e place.</p><span class="aside-foot">UNE SEULE DÉFAITE EN 22 MATCHS</span></div>
        </div>
        <div class="kpi-grid">
          <article class="kpi-card"><span class="kpi-label">CLASSEMENT FINAL</span><strong>3<sup>e</sup></strong><span class="kpi-foot">61 points · 17 victoires</span></article>
          <article class="kpi-card"><span class="kpi-label">BUTS MARQUÉS</span><strong>53</strong><span class="kpi-foot">3e ex æquo · avec Rennes</span></article>
          <article class="kpi-card"><span class="kpi-label">BUTS ENCAISSÉS</span><strong>34</strong><span class="kpi-foot">3e meilleure défense ex æquo</span></article>
          <article class="kpi-card"><span class="kpi-label">DIFFÉRENCE DE BUTS</span><strong>+19</strong><span class="kpi-foot">53 buts pour · 34 contre</span></article>
        </div>
      </section>

      <section class="feature-section">
        <div class="section-wrap feature-grid">
          <div class="feature-heading">
            <div class="section-label light-label"><span>01 / A</span> LE MARQUEUR DE LA SAISON</div>
            <h2>Deux visages<br />selon l'adversaire.</h2>
            <p>La comparaison des résultats selon le classement final des adversaires fait apparaître un écart net. C'est l'enseignement central de cette étude.</p>
            <p>La force de Brest réside dans sa capacité à obtenir de meilleurs résultats contre des équipes sur le papier plus faibles.</p>
            <div class="feature-caveat">Groupes constitués à partir du classement final : les six meilleurs adversaires de Brest, puis les onze autres équipes.</div>
          </div>
          <div class="opponent-comparison">
            <div class="comparison-head"><span>POINTS PAR MATCH</span><span>ÉCART : × 2,8</span></div>
            <div class="compare-row">
              <div class="compare-meta"><span>6 meilleurs adversaires</span><strong>0,83 <small>pt / match</small></strong></div>
              <div class="bar-track"><span class="bar-fill bar-muted" style="width: 27.7%"></span></div>
              <div class="compare-detail"><span>2 V</span><span>4 N</span><span>6 D</span><span>12 matchs</span></div>
            </div>
            <div class="compare-row highlight-row">
              <div class="compare-meta"><span>11 autres équipes</span><strong>2,32 <small>pts / match</small></strong></div>
              <div class="bar-track"><span class="bar-fill bar-accent" style="width: 77.3%"></span></div>
              <div class="compare-detail"><span>15 V</span><span>6 N</span><span>1 D</span><span>22 matchs</span></div>
            </div>
            <div class="feature-stats">
              <div><strong>1</strong><span>défaite en 22 matchs<br />contre les autres équipes</span></div>
              <div><strong>77,3 %</strong><span>des points possibles<br />pris contre ce groupe</span></div>
            </div>
            <p class="chart-note">Les barres représentent les points obtenus rapportés au maximum possible (3 points par match).</p>
          </div>
        </div>
      </section>

      <section class="section-wrap analysis-section" id="attaque">
        <div class="section-label"><span>02</span> PRODUCTION OFFENSIVE</div>
        <div class="section-heading-row"><div><h2>Une attaque qui<br /><em>produit du volume.</em></h2></div><p>Brest termine troisième ex æquo au nombre de buts marqués. Son profil combine un volume de tirs élevé et une conversion supérieure à la moyenne, sans précision de tir particulièrement distinctive.</p></div>
        <div class="offense-grid">
          <div class="big-stat-panel"><span class="panel-kicker">BUTS INSCRITS SUR LA SAISON</span><div class="big-stat">53<span> buts</span></div><div class="rank-tag">3e ex æquo · avec Rennes</div><div class="mini-bars"><div><span>Paris SG</span><i><b style="width:100%"></b></i><strong>81</strong></div><div><span>Monaco</span><i><b style="width:84%"></b></i><strong>68</strong></div><div class="current"><span>Brest</span><i><b style="width:65.4%"></b></i><strong>53</strong></div><div><span>Rennes</span><i><b style="width:65.4%"></b></i><strong>53</strong></div></div></div>
          <div class="efficiency-panel">
            <div class="panel-kicker">EFFICACITÉ DES TIRS</div>
            <div class="efficiency-row"><div><span>Précision</span><strong>35,89<small> %</small></strong></div><div class="benchmark">Moy. Ligue 1 <b>35,66 %</b></div></div>
            <div class="efficiency-track"><i style="width:71.78%"></i><b style="left:71.32%"></b></div>
            <p>Une précision proche de la moyenne du championnat : +0,23 point.</p>
            <div class="efficiency-row second"><div><span>Conversion des tirs</span><strong>11,00<small> %</small></strong></div><div class="benchmark">Moy. Ligue 1 <b>10,46 %</b></div></div>
            <div class="efficiency-track"><i style="width:73.33%"></i><b style="left:69.73%"></b></div>
            <p>Une conversion supérieure à la moyenne : +0,54 point.</p>
            <div class="efficiency-summary"><span>À RETENIR</span><strong>Le volume compte autant que la finition.</strong></div>
          </div>
        </div>
        <div class="note-band"><span class="note-symbol">↗</span><p><strong>Un volume offensif élevé.</strong> Brest tente environ 14 tirs par match et cadre 5,09 tirs par rencontre. Ces éléments complètent le constat des 53 buts inscrits, mais ne renseignent pas sur la qualité des occasions (xG non disponibles).</p></div>
      </section>

      <section class="defense-section" id="defense">
        <div class="section-wrap">
          <div class="section-label light-label"><span>03</span> SOLIDITÉ DÉFENSIVE</div>
          <div class="section-heading-row light-heading"><div><h2>Une défense qui<br /><em>réduit le danger.</em></h2></div><p>La solidité brestoise ne se lit pas uniquement dans les 34 buts encaissés. Les adversaires parviennent aussi moins souvent à multiplier les tirs face à Brest.</p></div>
          <div class="defense-metrics">
            <article><span>34</span><strong>Buts encaissés</strong><small>3e meilleure défense ex æquo</small></article>
            <article><span>10,53</span><strong>Tirs concédés / match</strong><small>2e plus faible total · moy. 12,76</small></article>
            <article><span>3,94</span><strong>Tirs cadrés concédés / match</strong><small>4e plus faible total · moy. 4,57</small></article>
            <article><span>25,37 %</span><strong>Conversion adverse des tirs cadrés</strong><small>2e meilleur taux · moy. 29,51 %</small></article>
          </div>
          <div class="defense-conclusion"><span class="conclusion-mark">EN SYNTHÈSE</span><p>Brest combine un faible volume de tirs concédés et une faible proportion de tirs cadrés adverses transformés en buts. Les données décrivent une défense performante, sans permettre d'isoler le rôle du gardien ou les mécanismes tactiques.</p></div>
        </div>
      </section>

      <section class="section-wrap analysis-section split-section" id="domicile">
        <div class="section-label"><span>04</span> DOMICILE / EXTÉRIEUR</div>
        <div class="section-heading-row"><div><h2>Plus de tirs à domicile,<br /><em>plus d'efficacité à l'extérieur.</em></h2></div><p>Le profil offensif varie selon le lieu du match. À domicile, Brest tente davantage. À l'extérieur, il conserve presque le même nombre de tirs cadrés et convertit mieux ses tentatives.</p></div>
        <div class="legend-row"><span><i class="legend-home"></i> Domicile</span><span><i class="legend-away"></i> Extérieur</span></div>
        <div class="comparison-charts">
          <div class="metric-compare" v-for="item in barsHomeAway" :key="item.label">
            <div class="metric-title">{{ item.label }}</div>
            <div class="paired-bars"><div class="paired-row"><span>Dom.</span><div class="paired-track"><i class="home-fill" :style="{ width: `${item.home / item.max * 100}%` }"></i></div><b>{{ format(item.home) }}</b></div><div class="paired-row"><span>Ext.</span><div class="paired-track"><i class="away-fill" :style="{ width: `${item.away / item.max * 100}%` }"></i></div><b>{{ format(item.away) }}</b></div></div>
          </div>
          <div class="metric-compare conversion-compare"><div class="metric-title">Conversion des tirs</div><div class="paired-bars"><div class="paired-row"><span>Dom.</span><div class="paired-track"><i class="home-fill" style="width:46.65%"></i></div><b>9,33 %</b></div><div class="paired-row"><span>Ext.</span><div class="paired-track"><i class="away-fill" style="width:65.4%"></i></div><b>13,08 %</b></div></div></div>
        </div>
        <div class="away-insight"><div class="away-number">+3,75 <small>pts</small></div><div><strong>Écart de conversion en faveur de l'extérieur.</strong><p>La conversion passe de 9,33 % à domicile à 13,08 % en déplacement. Brest marque 28 buts à l'extérieur contre 25 à domicile, malgré un volume de tirs inférieur.</p></div></div>
        <p class="small-caveat">Les résultats sportifs restent proches : 31 points à domicile et 30 à l'extérieur. La différence porte donc ici sur le profil offensif, pas sur une supériorité globale en déplacement.</p>
      </section>

      <section class="momentum-section" id="dynamique">
        <div class="section-wrap">
          <div class="section-label"><span>05</span> DYNAMIQUE DE SAISON</div>
          <div class="section-heading-row"><div><h2>Une longue période<br /><em>de haut niveau.</em></h2></div><p>La saison n'a pas été linéaire. Après un passage difficile à l'automne, Brest enchaîne plusieurs mois très performants avant un ralentissement lors des six dernières rencontres.</p></div>
          <div class="timeline-card">
            <div class="timeline-head"><div><span class="panel-kicker">POINTS PAR MATCH</span><strong>Les 34 rencontres de Ligue 1</strong></div><div class="timeline-legend"><span><i class="legend-points"></i> Points du match</span><span><i class="legend-average"></i> Moyenne glissante (5 matchs)</span></div></div>
            <div class="timeline-chart-wrap">
              <svg class="timeline-chart" viewBox="0 0 800 220" role="img" aria-label="Évolution des points obtenus à chaque match et moyenne glissante sur cinq matchs">
                <line x1="38" y1="30" x2="762" y2="30" class="grid-line"/><line x1="38" y1="102.5" x2="762" y2="102.5" class="grid-line"/><line x1="38" y1="175" x2="762" y2="175" class="grid-line"/>
                <line x1="38" :y1="chartY(seasonAverage)" x2="762" :y2="chartY(seasonAverage)" class="average-line"/>
                <text x="6" y="34" class="axis-label">3</text><text x="6" y="106" class="axis-label">1,5</text><text x="14" y="179" class="axis-label">0</text>
                <rect v-for="(points, index) in matchPoints" :key="index" :x="chartX(index) - 5" :y="points === 0 ? 173 : chartY(points)" width="10" :height="points === 0 ? 2 : 175 - chartY(points)" rx="2" class="point-bar" :class="{ loss: points === 0, win: points === 3 }"/>
                <polyline :points="rollingPath" class="rolling-line"/>
                <circle v-for="point in rollingPoints" :key="`r-${point.index}`" :cx="point.x" :cy="point.y" r="3" class="rolling-dot"/>
                <text x="38" y="205" class="axis-label">Août</text><text x="220" y="205" class="axis-label">Oct.</text><text x="390" y="205" class="axis-label">Déc.</text><text x="565" y="205" class="axis-label">Mars</text><text x="730" y="205" class="axis-label">Mai</text>
              </svg>
            </div>
            <div class="timeline-takeaways"><div><strong>0 pt</strong><span>sur 3 matchs<br />fin oct. – début nov.</span></div><div><strong>38 pts</strong><span>sur 17 matchs<br />fin nov. – début avril</span></div><div><strong>8 pts</strong><span>sur les 6 derniers<br />matchs</span></div></div>
            <p class="chart-note">La moyenne glissante est calculée sur les cinq derniers matchs. La ligne horizontale représente la moyenne de la saison (1,79 point par match).</p>
          </div>
        </div>
      </section>

      <section class="final-section">
        <div class="section-wrap final-grid">
          <div><div class="section-label light-label"><span>06</span> CE QU'IL FAUT RETENIR</div><h2>Une saison bâtie<br />sur des <em>fondations solides.</em></h2></div>
          <div class="final-copy"><p class="final-lead">La troisième place de Brest ne s'explique pas par une domination absolue dans un seul secteur. Elle repose sur un ensemble cohérent : une attaque productive, une défense solide, et surtout une capacité remarquable à prendre des points contre les équipes moins bien classées.</p><ol><li><b>Le facteur principal</b><span>51 points sur 66 possibles contre les onze équipes classées de la 8e à la 18e place.</span></li><li><b>Un équilibre collectif</b><span>53 buts marqués et seulement 34 encaissés sur 34 rencontres.</span></li><li><b>Un point de difficulté</b><span>Seulement 10 points sur 36 contre les six meilleurs adversaires.</span></li></ol></div>
        </div>
      </section>

      <section class="section-wrap methodology" id="methode">
        <div class="section-label"><span>07</span> MÉTHODOLOGIE & LIMITES</div>
        <div class="method-grid"><div><h2>Lire les résultats<br /><em>avec recul.</em></h2><p>Cette étude est descriptive. Elle caractérise les performances observées pendant la saison 2023-2024, sans prétendre identifier à elle seule les causes tactiques ou individuelles des résultats, seulement donner un premier aperçu de la saison du Stade Brestois.</p></div><div class="method-list"><article><strong>Source et périmètre</strong><p>Données de matchs de Ligue 1 2023-2024 : 306 rencontres, 18 équipes et 34 matchs par club. Les données ont été nettoyées et analysées avec Python et Pandas.</p></article><article><strong>Indicateurs</strong><p>Les moyennes par match sont calculées sur les 34 rencontres. Les taux de précision et de conversion sont calculés à partir des totaux de saison. Les moyennes de championnat présentées pour les taux sont des moyennes arithmétiques des 18 valeurs par équipe.</p></article><article><strong>Groupes d'adversaires</strong><p>Les groupes « six meilleurs adversaires » et « onze autres équipes » sont définis selon le classement final, qui inclut les matchs disputés contre Brest. Cette comparaison est rétrospective et descriptive.</p></article><article><strong>Limites des données</strong><p>Le jeu de données ne contient pas les expected goals (xG), la localisation des tirs, la possession, les séquences de jeu ni les données individuelles des joueurs. Les résultats ne permettent donc pas d'isoler les causes tactiques ou la contribution individuelle du gardien.</p></article></div></div>
      </section>
    </main>

    <footer class="footer"><div class="footer-brand"><span class="brand-mark">SB</span><div><strong>STADE BRESTOIS 2023–2024</strong><small>Étude personnelle de Data Analysis football</small></div></div><div class="footer-right"><span>PYTHON · PANDAS · DATA VISUALIZATION</span><a href="#top">Retour en haut ↑</a></div></footer>
  </div>
</template>
