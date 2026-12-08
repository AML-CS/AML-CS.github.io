import os, re, markdown, html
from collections import Counter

import pathlib
OUT = str(pathlib.Path(__file__).resolve().parent)
SRC = os.environ.get('AMLCS_SRC', '/home/claude/src2/AML-CS.github.io-master')
YEAR = 2026

LAB = ['Nino-Ruiz', 'Niño-Ruiz', 'Nino Ruiz', 'Nino, E', 'Ruiz, E', 'Guzman', 'Guzmán', 'Beltran', 'Beltrán', 'Mancilla', 'Calabria',
       'Morales-Retat', 'Consuegra', 'Acevedo', 'Valbuena', 'Diaz-Rodriguez', 'Cabarcas', 'Fernandez Quiroz', 'Quintero, N']

def bold_lab(a):
    parts = a.split(', ')
    # bold whole "Surname, I." tokens that belong to lab members
    out = re.sub(r'([A-ZÁÉÍÓÚÑ][\w\-áéíóúñ]+(?:[ \-][A-ZÁÉÍÓÚÑ][\w\-áéíóúñ]+)?(?:, [A-Z]\.(?: ?[A-Z]\.)?)?)',
                 lambda m: f'<b>{m.group(1)}</b>' if any(l.lower() in m.group(1).lower() for l in LAB) else m.group(1), a)
    return out

# (year, kind, title, authors, venue, url)
PUBS = [
 (2027,'journal','Error bounds for the Kalman gain and analysis covariance of a modified-Cholesky ensemble Kalman filter with observation-space updates','Nino-Ruiz, E. D.','Journal of Computational and Applied Mathematics · Elsevier','https://doi.org/10.1016/j.cam.2026.118340'),
 (2026,'journal','An ensemble Kalman filter implementation based on shrinkage estimators of the precision matrix via modified Cholesky decomposition','Nino-Ruiz, E. D.','Quarterly Journal of the Royal Meteorological Society · RMetS','https://doi.org/10.1002/qj.70335'),
 (2026,'journal','QG-Python: A reproducible 1.5-layer quasi-geostrophic modelling service with direct sparse solvers, spectral stability diagnostics and filter sensitivity data','Nino-Ruiz, E. D.','Geoscience Data Journal, 13, e70107 · Wiley','https://doi.org/10.1002/gdj3.70107'),
 (2026,'soft','PyTEDA-web: A FastAPI platform for interactive data assimilation benchmarking with real-time streaming and persistent experiment tracking','Nino-Ruiz, E. D.','SoftwareX, 34, 102738 · Elsevier','https://doi.org/10.1016/j.softx.2026.102738'),
 (2025,'soft','TEDA: A lightweight Python framework for educational data assimilation','Nino-Ruiz, E. D.','SoftwareX, 31, 102297 · Elsevier','https://doi.org/10.1016/j.softx.2025.102297'),
 (2025,'journal','Improved Rosenbrock method with error estimator and Jacobian approximation using complex step','Perez Rivera, J. D., Turizo, D., Nino-Ruiz, E. D., Montoya, O. D.','Results in Applied Mathematics, 27, 100629 · Elsevier','https://doi.org/10.1016/j.rinam.2025.100629'),
 (2025,'soft','Statistical package for computing precision covariance matrices via modified Cholesky decomposition','Nino-Ruiz, E. D., Cabarcas Arrieta, D. S., Fernandez Quiroz, G. R., Quintero, N.','SoftwareX, 30, 102125 · Elsevier','https://doi.org/10.1016/j.softx.2025.102125'),
 (2023,'journal','A Stochastic Covariance Shrinkage Approach in Ensemble Transform Kalman Filtering','Popov, A. A., Sandu, A., Nino-Ruiz, E. D., Evensen, G.','Tellus A: Dynamic Meteorology and Oceanography, 75(1), 159–171','https://doi.org/10.16993/tellusa.214'),
 (2023,'soft','AMLCS-DA: A data assimilation package in Python for Atmospheric General Circulation Models','Nino-Ruiz, E. D., Consuegra Ortega, R. S.','SoftwareX · Elsevier','https://doi.org/10.1016/j.softx.2023.101374'),
 (2023,'journal','Ensemble based methods for leapfrog integration in the simplified parameterizations, primitive-equation dynamics model','Nino-Ruiz, E. D., Consuegra Ortega, R. S., Lucini, M.','Quarterly Journal of the Royal Meteorological Society · RMetS','https://doi.org/10.1002/qj.4424'),
 (2022,'journal','Ensemble Driven Shrinkage Covariance Matrix Estimation for Sequential Data Assimilation','Nino-Ruiz, E. D., Guzman, L., Jabba, D.','International Journal of Artificial Intelligence, 20(2) · CESER',''),
 (2022,'conf','TEDA: A Computational Toolbox for Teaching Ensemble Based Data Assimilation','Nino-Ruiz, E. D., Valbuena, S. R.','Computational Science – ICCS 2022, Lecture Notes in Computer Science, vol. 13353 · Springer',''),
 (2021,'journal','A line-search optimization method for non-Gaussian data assimilation via random quasi-orthogonal sub-spaces','Nino-Ruiz, E. D.','Journal of Computational Science, 53, 101373 · Elsevier',''),
 (2021,'journal','An efficient ensemble Kalman Filter implementation via shrinkage covariance matrix estimation: exploiting prior knowledge','Lopez-Restrepo, S., Nino-Ruiz, E. D., Guzman-Reyes, L. G., Yarce, A., Pinel, N., Heemink, A. W.','Computational Geosciences, 25(3), 985–1003 · Springer','https://doi.org/10.1007/s10596-021-10035-4'),
 (2021,'journal','A data-driven localization method for ensemble based data assimilation','Nino-Ruiz, E. D.','Journal of Computational Science, 51, 101328 · Elsevier','https://www.sciencedirect.com/science/article/abs/pii/S1877750321000260'),
 (2021,'journal','An ensemble Kalman filter implementation based on the Ledoit and Wolf covariance matrix estimator','Nino-Ruiz, E. D., Guzman, L., Jabba, D.','Journal of Computational and Applied Mathematics, 384, 113163 · Elsevier','https://doi.org/10.1016/j.cam.2020.113163'),
 (2021,'conf','Data-Driven Methods for Weather Forecast','Nino-Ruiz, E. D., Acevedo García, F. J.','International Conference on Computational Science (ICCS), pp. 326–336 · Springer',''),
 (2020,'journal','On the mathematical modelling and data assimilation for air pollution assessment in the Tropical Andes','Montoya, O. L., Niño-Ruiz, E. D., Pinel, N.','Environmental Science and Pollution Research, 27(29), 35993–36012 · Springer','https://doi.org/10.1007/s11356-020-08268-4'),
 (2020,'journal','A numerical method for solving linear systems in the preconditioned Crank–Nicolson algorithm','Nino-Ruiz, E. D.','Applied Mathematics Letters, 104, 106254 · Elsevier','https://doi.org/10.1016/j.aml.2020.106254'),
 (2020,'journal','An adjoint-free four-dimensional variational data assimilation method via a modified Cholesky decomposition and an iterative Woodbury matrix formula','Nino-Ruiz, E. D., Guzman-Reyes, L. G., Beltran-Arrieta, R.','Nonlinear Dynamics, 99(3), 2441–2457 · Springer','https://doi.org/10.1007/s11071-019-05411-w'),
 (2020,'journal','A Maximum Likelihood Ensemble Filter via a Modified Cholesky Decomposition for Non-Gaussian Data Assimilation','Nino-Ruiz, E. D., Mancilla-Herrera, A., Lopez-Restrepo, S., Quintero-Montoya, O.','Sensors, 20(3), 877 · MDPI','https://doi.org/10.3390/s20030877'),
 (2020,'journal','A Four Dimensional Variational Data Assimilation Framework for Wind Energy Potential Estimation','Nino-Ruiz, E. D., Calabria-Sarmiento, J. C., Guzman-Reyes, L. G., Henao, A.','Atmosphere, 11(2), 167 · MDPI','https://doi.org/10.3390/atmos11020167'),
 (2020,'journal','Hybrid Ensemble Kalman Filter and Markov Chain Monte Carlo Implementations for Non-Gaussian Data Assimilation','Nino-Ruiz, E. D.','International Journal of Artificial Intelligence, 18(2) · CESER','http://www.ceser.in/ceserp/index.php/ijai/issue/view/680'),
 (2020,'conf','A Random Line-Search Optimization Method via Modified Cholesky Decomposition for Non-linear Data Assimilation','Nino-Ruiz, E. D.','International Conference on Computational Science (ICCS), pp. 189–202 · Springer','https://link.springer.com/chapter/10.1007/978-3-030-50426-7_15'),
 (2019,'journal','Dynamic Site Response Characterization Via Bayesian Inference: Analysis of the SGC Station Deposit in Bogota, Colombia','Mercado, V., Nino, E. D., Arteta, C. A.','Journal of Earthquake Engineering, 23(10), 1629–1650 · Taylor & Francis',''),
 (2019,'journal','Improved Tabu Search and Simulated Annealing methods for nonlinear data assimilation','Nino-Ruiz, E. D., Yang, X.-S.','Applied Soft Computing, 83, 105624 · Elsevier','https://doi.org/10.1016/j.asoc.2019.105624'),
 (2019,'journal','Non-linear data assimilation via trust region optimization','Nino-Ruiz, E. D.','Computational and Applied Mathematics, 38(3), 1–26 · Springer','https://doi.org/10.1007/s40314-019-0901-x'),
 (2019,'journal','A parallel implementation of the ensemble Kalman filter based on modified Cholesky decomposition','Nino-Ruiz, E. D., Sandu, A., Deng, X.','Journal of Computational Science, 36, 100654 · Elsevier',''),
 (2019,'journal','A Tabu Search implementation for adaptive localization in ensemble-based methods','Nino-Ruiz, E. D., Morales-Retat, L. E.','Soft Computing, 23(14), 5519–5535 · Springer','https://doi.org/10.1007/s00500-018-3210-1'),
 (2019,'journal','A reduced-space line-search method for unconstrained optimization via random descent directions','Nino-Ruiz, E. D., Ardila, C., Estrada, J., Capacho, J.','Applied Mathematics and Computation, 341, 15–30 · Elsevier','https://doi.org/10.1016/j.amc.2018.08.020'),
 (2019,'journal','Efficient parallel implementation of DDDAS inference using an ensemble Kalman filter with shrinkage covariance matrix estimation','Nino-Ruiz, E. D., Sandu, A.','Cluster Computing, 22(1), 2211–2221 · Springer',''),
 (2019,'journal','Water Cycle Algorithm: Implementation and Analysis of Solutions to the Bi-Objective Travelling Salesman Problem','Pimentel, J., Ardila, C. J., Niño, E., Jabba, D., Ruiz-Rangel, J.','International Journal of Artificial Intelligence, 17(2) · CESER','http://www.ceser.in/ceserp/index.php/ijai/article/view/6256'),
 (2019,'conf','Container-based architecture for optimal face-recognition tasks in edge computing','Tellez, N., Jimeno, M., Salazar, A., Nino-Ruiz, E. D.','4th ACM/IEEE Symposium on Edge Computing, pp. 301–303',''),
 (2018,'journal','Local search methods for the solution of implicit inverse problems','Nino-Ruiz, E. D., Ardila, C., Capacho, R.','Soft Computing, 22(14), 4819–4832 · Springer','https://doi.org/10.1007/s00500-017-2670-z'),
 (2018,'journal','Implicit surrogate models for trust region based methods','Nino-Ruiz, E. D.','Journal of Computational Science, 26, 264–274 · Elsevier','https://doi.org/10.1016/j.jocs.2018.02.003'),
 (2018,'journal','An ensemble Kalman filter implementation based on modified Cholesky decomposition for inverse covariance matrix estimation','Nino-Ruiz, E. D., Sandu, A., Deng, X.','SIAM Journal on Scientific Computing, 40(2), A867–A886 · SIAM',''),
 (2018,'journal','A Robust Non-Gaussian Data Assimilation Method for Highly Non-Linear Models','Nino-Ruiz, E. D., Cheng, H., Beltran, R.','Atmosphere, 9(4), 126 · MDPI','http://www.mdpi.com/2073-4433/9/4/126'),
 (2018,'conf','Non-Gaussian data assimilation via modified Cholesky decomposition','Nino-Ruiz, E. D., Mancilla-Herrera, A. M., Beltran-Arrieta, R.','7th International Conference on Computers Communications and Control (ICCCC), pp. 29–36 · IEEE','https://ieeexplore.ieee.org/document/8390433/'),
 (2017,'journal','Robust Data Assimilation Using L1 and Huber Norms','Rao, V., Sandu, A., Ng, M., Nino-Ruiz, E. D.','SIAM Journal on Scientific Computing, 39(3), B548–B570 · SIAM',''),
 (2017,'journal','A Matrix-Free Posterior Ensemble Kalman Filter Implementation Based on a Modified Cholesky Decomposition','Nino-Ruiz, E. D.','Atmosphere, 8, 125 · MDPI','https://doi.org/10.3390/atmos8070125'),
 (2017,'conf','A Surrogate Model Based on Mixtures of Taylor Expansions for Trust Region Based Methods','Nino-Ruiz, E. D., Ardila, C. J., Mancilla, A., Estrada, J.','Procedia Computer Science, 108, 1473–1482 (ICCS) · Best Workshop Paper Award','https://doi.org/10.1016/j.procs.2017.05.200'),
 (2017,'conf','A Posterior Ensemble Kalman Filter Based on a Modified Cholesky Decomposition','Nino-Ruiz, E. D., Mancilla, A., Calabria, J. C.','Procedia Computer Science, 108, 2049–2058 (ICCS)','https://doi.org/10.1016/j.procs.2017.05.062'),
 (2016,'journal','A high-performance computing framework for analyzing the economic impacts of wind correlation','Petra, C. G., Zavala, V. M., Nino-Ruiz, E. D., Anitescu, M.','Electric Power Systems Research, 141, 372–380 · Elsevier',''),
 (2016,'journal','A derivative-free trust region framework for variational data assimilation','Nino-Ruiz, E. D., Sandu, A.','Journal of Computational and Applied Mathematics, 293, 164–179 · Elsevier',''),
 (2016,'conf','A novel framework for the parallel solution of combinatorial problems implementing tabu search and simulated annealing algorithms','Guzman, L. G., Nino-Ruiz, E. D., Ardila, C. J., Jabba, D., Nieto, W.','6th International Conference on Computers Communications and Control (ICCCC), pp. 259–263 · IEEE',''),
 (2015,'journal','Ensemble Kalman filter implementations based on shrinkage covariance matrix estimation','Nino-Ruiz, E. D., Sandu, A.','Ocean Dynamics, 65(11), 1423–1439 · Springer',''),
 (2015,'journal','An efficient implementation of the ensemble Kalman filter based on an iterative Sherman–Morrison formula','Nino-Ruiz, E. D., Sandu, A., Anderson, J.','Statistics and Computing, 25(3), 561–577 · Springer',''),
 (2015,'conf','An efficient parallel implementation of the ensemble Kalman filter based on shrinkage covariance matrix estimation','Nino-Ruiz, E. D., Sandu, A.','IEEE 22nd International Conference on High Performance Computing Workshops (HiPCW)',''),
 (2015,'conf','A parallel ensemble Kalman filter implementation based on modified Cholesky decomposition','Nino-Ruiz, E. D., Sandu, A., Deng, X.','6th Workshop on Latest Advances in Scalable Algorithms for Large-Scale Systems (ScalA), pp. 1–8',''),
 (2014,'conf','Variational Data Assimilation Based on Derivative-Free Optimization','Nino, E. D., Sandu, A.','International Conference on Dynamic Data-Driven Environmental Systems Science, pp. 239–250 · Springer',''),
]

NAV = [('Home','/'),('Research','/#research'),('Projects','/projects/'),('Publications','/publications/'),('Software','/software/'),('People','/people/'),('Talks & events','/talks/'),('Resources','/resources/')]

def shell(title, body, current='', desc='Applied Math and Computer Science Lab at Universidad del Norte, Barranquilla, Colombia.', depth=0, extra_head=''):
    rel = '../' * depth if depth else './'
    def href(h): return h.replace('/', rel, 1) if h.startswith('/') else h
    SUB = {'Software': [('PyTEDA-web','/software/pyteda/'),('QG-Python','/software/qg-python/'),('swesphere','/software/swesphere/'),('TEDA','/software/#teda')]}
    def li(n, h):
        cur = ' aria-current="page"' if n == current else ''
        if n in SUB:
            sub = ''.join(f'<li><a href="{href(sh)}">{sn}</a></li>' for sn, sh in SUB[n])
            return f'<li class="has-sub"><a href="{href(h)}"{cur}>{n}</a><ul class="sub">{sub}</ul></li>'
        return f'<li><a href="{href(h)}"{cur}>{n}</a></li>'
    items = ''.join(li(n, h) for n, h in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<link rel="icon" href="{rel}assets/img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/css/site.css">
{extra_head}
</head>
<body>
<header class="site"><div class="wrap nav">
  <a href="{rel}"><img class="logo" src="{rel}assets/img/logo.png" alt="AML-CS: Applied Math and Computer Science Lab"></a>
  <nav aria-label="Main"><ul>{items}<li><a class="cta" href="mailto:enino@uninorte.edu.co">Join the lab</a></li></ul></nav>
  <button class="burger" aria-expanded="false" aria-label="Open menu">Menu</button>
</div></header>
{body}
<footer class="site"><div class="wrap">
  <div>
    <a href="{rel}"><img class="logo-foot" src="{rel}assets/img/logo.png" alt="AML-CS"></a>
    <p class="contact">Universidad del Norte, Km 5 Vía Puerto Colombia<br>Barranquilla, Colombia.<br><a href="mailto:enino@uninorte.edu.co">enino@uninorte.edu.co</a></p>
  </div>
  <div><h5>Lab</h5><ul><li><a href="{rel}#research">Research</a></li><li><a href="{rel}projects/">Projects &amp; funding</a></li><li><a href="{rel}people/">People</a></li></ul></div>
  <div><h5>Output</h5><ul><li><a href="{rel}publications/">Publications</a></li><li><a href="{rel}talks/">Talks &amp; events</a></li><li><a href="https://github.com/AML-CS">GitHub</a></li></ul></div>
  <div><h5>Tools</h5><ul><li><a href="{rel}software/">Software</a></li><li><a href="{rel}resources/">HPC guides</a></li><li><a href="{rel}wrf-baq-0.5km/">WRF-BAQ 0.5 km</a></li></ul></div>
  <div class="copy"><span>© {YEAR} AML-CS · Universidad del Norte</span><span>Director: <a href="https://enino84.github.io/">Elias D. Nino-Ruiz, Ph.D.</a></span></div>
</div></footer>
<script src="{rel}assets/js/site.js"></script>
</body></html>'''

def pagehead(title, sub, crumb, counts=''):
    return f'''<div class="pagehead"><div class="wrap">
  <div><div class="crumb"><a href="../">Home</a> / {crumb}</div><h1>{title}</h1><p>{sub}</p></div>
  {f'<div class="counts">{counts}</div>' if counts else '<div></div>'}
</div></div>'''

def write(path, content):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(content)

# ---------------------------------------------------------------- HOME
recent = [p for p in PUBS if p[0] >= 2024][:6]
recent_html = ''.join(f'<li><span class="year">{y}</span><div><div class="t">{"<a href=\"%s\">%s</a>" % (u, t) if u else t}</div><div class="v">{bold_lab(a)} · {v}</div></div>{f"<a class=\"l\" href=\"{u}\">Article</a>" if u else ""}</li>' for y,k,t,a,v,u in recent)

home = f'''
<section class="hero">
  <canvas id="da" aria-hidden="true"></canvas>
  <div class="wrap">
    <div>
      <h1>We teach models to listen to data.</h1>
      <p>The Applied Math and Computer Science Lab in Barranquilla, Colombia, builds data assimilation, inverse-problem and optimization methods that turn noisy observations into better forecasts for weather, air quality and the city around us.</p>
      <div class="actions"><a class="btn primary" href="#research">Explore our research</a><a class="btn ghost" href="publications/">Read the papers</a></div>
    </div><div></div>
    <div class="legend"><span><i style="background:#F0A92B"></i>ensemble members</span><span><i style="background:#fff"></i>observation</span><span><i style="background:#4BA2DE"></i>analysis</span></div>
  </div>
</section>
<div class="stats"><div class="wrap">
  <div><b>2017</b>Founded at Universidad del Norte</div>
  <div><b>{len(PUBS)}</b>Journal &amp; conference papers</div>
  <div><b>5</b><a href="software/" style="color:#9FC2E0">Open-source software packages</a></div>
  <div><b>WRF · 0.5 km</b>Operational forecasts for Barranquilla</div>
</div></div>
<div class="sponsors"><div class="wrap">
  <span>Research supported by</span>
  <a class="sponsor" href="projects/#minciencias"><img src="assets/img/sponsors/minciencias.png" alt="Minciencias: Ministerio de Ciencia, Tecnología e Innovación"></a>
  <a class="sponsor" href="projects/#banrep"><img src="assets/img/sponsors/banco-republica.png" alt="Banco de la República"><span>Banco de la República<small>FPIT research fund</small></span></a>
  <a class="sponsor" href="https://www.uninorte.edu.co/"><img src="assets/img/sponsors/uninorte-logo.jpg" alt="Universidad del Norte"></a>
</div></div>

<section id="research"><div class="wrap">
  <div class="sec-head"><h2>What we work on</h2><p>A space that brings together people from different fields of science, motivated to solve real problems through scientific computing, mathematics and statistics.</p></div>
  <div class="areas">
    <div class="area"><h3>Data assimilation</h3><p>Ensemble Kalman filters, 4D-Var and hybrid MCMC schemes that fold observations into numerical models, including non-Gaussian and adjoint-free formulations.</p><span>Core line</span></div>
    <div class="area"><h3>Inverse problems &amp; parameter estimation</h3><p>Recovering what we cannot measure directly from what we can, with shrinkage covariance estimators and modified Cholesky decompositions.</p><span>Core line</span></div>
    <div class="area"><h3>Numerical optimization</h3><p>Trust-region, line-search and random-direction methods for large, expensive objective functions.</p><span>Methods</span></div>
    <div class="area"><h3>Combinatorial optimization</h3><p>Tabu search, simulated annealing and nature-inspired algorithms applied to localization and scheduling problems.</p><span>Methods</span></div>
    <div class="area"><h3>Bayesian inference</h3><p>Posterior sampling and uncertainty quantification for physical models.</p><span>Methods</span></div>
    <div class="area"><h3>High performance computing</h3><p>Running WRF, MPI and parallel Python on UN-HPC to make all of the above feasible at real-world scale.</p><span>Infrastructure</span></div>
    <div class="area"><h3>Data science &amp; engineering</h3><p>Urban analytics, climate downscaling and PM2.5 monitoring for Barranquilla and the Colombian Caribbean.</p><span>Applications</span></div>
  </div>
</div></section>

<section class="tint" id="projects"><div class="wrap">
  <div class="sec-head"><h2>Funded projects</h2><p>Externally funded research where the lab leads or co-leads the work. Full details on the <a href="projects/">projects page</a>.</p></div>
  <div class="projects">
    <div class="proj amber">
      <div class="funder">Banco de la República · FPIT · Project 5.056</div>
      <h3>High-resolution atmospheric data repository for the Atlántico department via data assimilation and machine learning</h3>
      <p>A 1980–2100 dataset of wind, temperature and humidity for the Atlántico region, produced by downscaling NCEP-DOE Reanalysis 2 with data assimilation and machine learning. Released as the open-source TEDA framework.</p>
      <div class="row"><span><b>Role</b> Principal investigator</span><span><b>2024–2025</b></span><span class="status done">Completed</span></div>
    </div>
    <div class="proj">
      <div class="funder">Minciencias · SIGP 68747 / 68790 · with EAFIT and Universidad de Antioquia</div>
      <h3>ExPoR2: Ensemble of models to estimate human exposure to air pollutants in urban areas</h3>
      <p>Part of the ExPoR2 programme on human exposure to atmospheric pollution as a decision-making tool. The lab contributes ensemble-based data assimilation for air-quality models in the Tropical Andes.</p>
      <div class="row"><span><b>Role</b> Co-investigator</span><span><b>Started 2020</b></span><span class="status done">Completed</span></div>
    </div>
  </div>
</div></section>

<section id="publications"><div class="wrap">
  <div class="feat">
    <figure><img src="assets/img/figures/error-bounds.jpg" alt="Error bounds for solving linear systems in the preconditioned Crank–Nicolson scheme"><figcaption>Error bounds in the preconditioned Crank–Nicolson scheme. The black line separates convergence from divergence in proposal steps.</figcaption></figure>
    <div>
      <h3>A numerical method for solving linear systems in the preconditioned Crank–Nicolson algorithm</h3>
      <div class="meta">Nino-Ruiz, E. D. · Applied Mathematics Letters, Elsevier · 2020</div>
      <p>When can the linear solves inside pCN proposals be trusted? The paper gives explicit bounds on the error they introduce and a practical rule for choosing the step.</p>
      <a class="btn primary" href="https://doi.org/10.1016/j.aml.2020.106254">Read at the publisher</a>
    </div>
  </div>
  <div class="sec-head" style="margin-top:88px"><h2>Recent publications</h2><p>Journal, conference and software papers from the group and its collaborators.</p></div>
  <ul class="pubs">{recent_html}</ul>
  <div class="more"><a href="publications/">All {len(PUBS)} publications</a></div>
</div></section>

<section class="tint" id="gallery"><div class="wrap">
  <div class="sec-head"><h2>From the lab</h2><p>Figures from recent projects. Click one to enlarge it.</p></div>
  <div class="carousel"><button class="car-btn prev" aria-label="Scroll left">‹</button>
  <div class="strip">
    <figure><picture><source srcset="assets/img/figures/qg-model.webp" type="image/webp"><img class="fit" src="assets/img/figures/qg-model.jpg" alt="1.5-layer quasi-geostrophic model: potential vorticity and streamfunction on a 193 by 193 grid"></picture><figcaption>1.5-layer quasi-geostrophic model on a 193 × 193 grid: potential vorticity (left) and streamfunction (right). One of the test models in our data assimilation software.</figcaption></figure>
    <figure><img src="assets/img/figures/iota-simulation.gif" alt="WRF simulations of hurricane Iota"><figcaption>WRF simulations of hurricane Iota.</figcaption></figure>
    <figure><picture><source srcset="assets/img/figures/global-wind-da.webp" type="image/webp"><img class="fit" src="assets/img/figures/global-wind-da.jpg" alt="Global wind field at 925 mb: reference, background and analyses from several ensemble filters"></picture><figcaption>Global wind at 925 mb: reference, background and analyses from several ensemble-based filters.</figcaption></figure>
    <figure><img src="assets/img/figures/urban-analytics.jpg" alt="Car accidents in Barranquilla"><figcaption>Urban analytics: car accidents in Barranquilla.</figcaption></figure>
    <figure><img src="assets/img/figures/estimation-of-PM2.jpg" alt="PM2.5 estimation"><figcaption>Estimation of PM2.5 levels via Markovian models.</figcaption></figure>
    <figure><img src="assets/img/figures/levels-of-PM2.5.jpg" alt="PM2.5 levels per interval"><figcaption>Levels of PM2.5 per interval in Barranquilla.</figcaption></figure>
    <figure><img src="assets/img/figures/open-crime-estimation.jpg" alt="Open crime estimation"><figcaption>Open Crime Estimation: probability surface for different regions given a user profile.</figcaption></figure>
  </div>
  <button class="car-btn next" aria-label="Scroll right">›</button></div>
</div></section>


<section id="memories"><div class="wrap">
  <div class="sec-head"><h2>Good memories</h2><p>Workshops, visits and everyday life in the lab over the years. Click a photo to enlarge it.</p></div>
  <div class="carousel">
    <button class="car-btn prev" aria-label="Scroll left">‹</button>
    <div class="strip photos">
      <figure><img src="assets/img/memories/csl-vt-2026.jpg" alt="Visiting the Computational Science Laboratory at Virginia Tech, summer 2026"><figcaption>Visiting the <a href="https://csl.cs.vt.edu/">Computational Science Laboratory</a> at Virginia Tech, summer 2026.</figcaption></figure>
      <figure><img src="assets/img/memories/uba-course-2025.jpg" alt="Intensive course on data assimilation in geophysical fluids at FCEN-UBA, 2025"><figcaption>Intensive course "Teoría y aplicaciones de asimilación de datos en fluidos geofísicos", Departamento de Ciencias de la Atmósfera y los Océanos, FCEN-UBA, Buenos Aires, 18 July to 8 August 2025.</figcaption></figure>
      <figure><img src="assets/img/memories/lab-team.jpg" alt="AML-CS members in the lab at Universidad del Norte"><figcaption>The lab at Universidad del Norte, whiteboard included.</figcaption></figure>
      <figure><img src="assets/img/memories/workshop-2019-sandu.jpg" alt="At the 1st International Workshop on Data Assimilation for Decision Making, Barranquilla 2019"><figcaption>1st International Workshop on Data Assimilation for Decision Making, Barranquilla, 2019.</figcaption></figure>
      <figure><img src="assets/img/memories/workshop-2019-speakers.jpg" alt="Speakers of the 1st International Workshop on Data Assimilation for Decision Making"><figcaption>Speakers and organisers of the 2019 workshop.</figcaption></figure>
      <figure><img class="fit" src="assets/img/memories/workshop-2020-poster.jpg" alt="Poster of the 2nd International Workshop on Data Assimilation for Decision Making, October 2020"><figcaption>2nd International Workshop on Data Assimilation for Decision Making, online, October 2020, with Jeffrey Anderson, Adrian Sandu, Geir Evensen and Arnold Heemink.</figcaption></figure>
      <figure><img src="assets/img/memories/modemat-ecuador.jpg" alt="Visit to MODEMAT, Ecuador"><figcaption>Visit to the Centro de Modelización Matemática (MODEMAT), Ecuador.</figcaption></figure>
      <figure><img src="assets/img/memories/lab-lunch.jpg" alt="Lab lunch"><figcaption>Lab lunch.</figcaption></figure>
      <figure><img class="fit" src="assets/img/memories/wmo-symposium.jpg" alt="At the WMO International Symposium on Data Assimilation"><figcaption>An early one: the WMO International Symposium on Data Assimilation, College Park, USA.</figcaption></figure>
    </div>
    <button class="car-btn next" aria-label="Scroll right">›</button>
  </div>
</div></section>

<section class="dark" id="people"><div class="wrap">
  <div class="sec-head"><h2>People</h2><p>Students face problems in data assimilation, inverse problems, applied statistics and numerical optimization from their first semester in the group.</p></div>
  <div class="director">
    <img src="assets/img/people/elias-nino.jpg" alt="Elias D. Nino-Ruiz">
    <div>
      <h3>Elias D. Nino-Ruiz, Ph.D.</h3>
      <div class="role">Director · Founded the lab in April 2017</div>
      <p>Data-driven models are of primary interest for us; it is fascinating to see what data can tell us about the underlying physical process. Feel free to contact me if you want to be part of the group.</p>
      <p style="margin-top:14px"><a href="https://enino84.github.io/">Personal site</a> &nbsp;·&nbsp; <a href="people/">Meet the whole team</a></p>
    </div>
  </div>
</div></section>

<section id="resources"><div class="wrap two" style="align-items:center">
  <div><h2 style="font-size:32px">Resources for the group</h2><p style="color:var(--muted);margin:10px 0 0">Practical guides we wrote so that nobody has to fight the cluster twice.</p></div>
  <ul class="pubs" style="border-top:0">
    <li style="grid-template-columns:1fr auto"><div class="t"><a href="resources/wrf-wrfda-unhpc/">Run WRF and WRFDA on UN-HPC</a></div><a class="l" href="resources/wrf-wrfda-unhpc/">Guide</a></li>
    <li style="grid-template-columns:1fr auto"><div class="t"><a href="resources/mpi4py-unhpc/">Set up mpi4py on UN-HPC</a></div><a class="l" href="resources/mpi4py-unhpc/">Guide</a></li>
    <li style="grid-template-columns:1fr auto"><div class="t"><a href="resources/python-conda-unhpc/">Run Python scripts with conda on UN-HPC</a></div><a class="l" href="resources/python-conda-unhpc/">Guide</a></li>
    <li style="grid-template-columns:1fr auto"><div class="t"><a href="wrf-baq-0.5km/">WRF Barranquilla 0.5 km forecast viewer</a></div><a class="l" href="wrf-baq-0.5km/">Open</a></li>
  </ul>
</div></section>
'''
write('index.html', shell('AML-CS: Applied Math and Computer Science Lab · Universidad del Norte', home, 'Home'))

# ---------------------------------------------------------------- PUBLICATIONS
cnt = Counter(p[1] for p in PUBS); years = sorted({p[0] for p in PUBS}, reverse=True)
label = {'journal':'Journal','conf':'Conference','soft':'Software'}
groups = []
for y in years:
    ps = [p for p in PUBS if p[0] == y]
    items = ''.join(f'<article class="pub" data-k="{k}"><div><div class="t">{"<a href=\"%s\">%s</a>" % (u,t) if u else t}</div><div class="au">{bold_lab(a)}</div><div class="v">{v}</div></div><div class="side"><span class="kind {k}">{label[k]}</span>{f"<a href=\"{u}\">Read</a>" if u else ""}</div></article>' for _,k,t,a,v,u in ps)
    groups.append(f'<section class="yeargroup" data-y="{y}"><h2>{y}<small>{len(ps)} papers</small></h2><div>{items}</div></section>')
ychips = ''.join(f'<button class="chip" aria-pressed="false" data-y="{y}">{y}</button>' for y in years)
pubs_page = pagehead('Publications', 'Journal articles, conference papers and software publications on data assimilation, inverse problems and optimization, 2014 to date. Lab members in bold.', 'Publications',
  f'<div><b>{len(PUBS)}</b>Papers</div><div><b>{cnt["journal"]}</b>Journal</div><div><b>{cnt["conf"]}</b>Conference</div><div><b>{cnt["soft"]}</b>Software</div>') + f'''
<div class="toolbar"><div class="wrap">
  <div class="chips" id="kind"><button class="chip" aria-pressed="true" data-k="all">All</button><button class="chip" aria-pressed="false" data-k="journal">Journal</button><button class="chip" aria-pressed="false" data-k="conf">Conference</button><button class="chip" aria-pressed="false" data-k="soft">Software</button></div>
  <div class="sep"></div>
  <div class="chips" id="year"><button class="chip" aria-pressed="true" data-y="all">All years</button>{ychips}</div>
  <input class="search" id="q" type="search" placeholder="Search title, author or venue">
</div></div>
<main class="wrap" style="padding:40px 0 96px">
{''.join(groups)}
<div class="empty" id="empty">No publications match. Clear the filters to see everything.</div>
<p style="margin-top:48px;font-family:var(--display);font-size:14px;color:var(--muted)">Complete record: <a href="https://orcid.org/0000-0001-7784-8163">ORCID</a> · <a href="https://scholar.google.com/citations?user=IE8dAAgAAAAJ&hl=en">Google Scholar</a> · <a href="https://www.scopus.com/authid/detail.uri?authorId=36603283600">Scopus</a></p>
</main>'''
write('publications/index.html', shell('Publications: AML-CS', pubs_page, 'Publications', depth=1))

# ---------------------------------------------------------------- PROJECTS
def facts(rows): return '<div class="facts"><dl>' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in rows) + '</dl></div>'
projects = pagehead('Projects &amp; funding', 'Externally funded research programmes the lab leads or co-leads, and the institutions that make them possible.', 'Projects',
  '<div><b>2</b>Funded projects</div><div><b>3</b>Partner institutions</div><div><b>2</b>Funders</div>') + f'''
<section style="padding:64px 0 0"><div class="wrap">
  <div class="sponsors box">
    <span>Funders and partners</span>
    <a class="sponsor" href="#banrep"><img src="../assets/img/sponsors/banco-republica.png" alt="Banco de la República"><span>Banco de la República<small>Fondo para la Promoción de la Investigación y la Tecnología</small></span></a>
    <a class="sponsor" href="#minciencias"><img src="../assets/img/sponsors/minciencias.png" alt="Minciencias: Ministerio de Ciencia, Tecnología e Innovación"></a>
    <a class="sponsor" href="https://www.eafit.edu.co/"><img src="../assets/img/sponsors/eafit-logo.jpg" alt="Universidad EAFIT"></a>
    <a class="sponsor" href="https://www.uninorte.edu.co/"><img src="../assets/img/sponsors/uninorte-logo.jpg" alt="Universidad del Norte"></a>
  </div>
</div></section>

<section style="padding-top:24px"><div class="wrap">

<div class="pdetail" id="banrep">
  <div>
    <span class="status done">Completed · July 2025</span>
    <h2 style="margin-top:14px">High-resolution atmospheric data repository for climate-change studies in the Atlántico department</h2>
    <div class="lead">
      <p>Funded by the Banco de la República through its Fondo para la Promoción de la Investigación y la Tecnología (FPIT), the project built an open atmospheric dataset for the Atlántico department at high spatial resolution, covering 1980 to 2100.</p>
      <p>Zonal and meridional wind, temperature and humidity fields were obtained by downscaling the NCEP-DOE Reanalysis 2 with a combination of data assimilation and machine learning. Uncertainty was quantified against the OGIMET observational network, using precision matrices estimated via a modified Cholesky decomposition.</p>
      <p>The methods were released as open-source software: the TEDA framework (SoftwareX, 2025) and the DownscalingMethods repository.</p>
    </div>
    <ul class="outputs">
      <li><span>Software paper</span><a href="https://doi.org/10.1016/j.softx.2025.102297">TEDA: A lightweight Python framework for educational data assimilation, SoftwareX 31, 102297 (2025)</a></li>
      <li><span>Code</span><a href="https://github.com/enino84/TEDA">github.com/enino84/TEDA</a> · DownscalingMethods repository</li>
    </ul>
  </div>
  {facts([('Funder','Banco de la República, FPIT'),('Project','No. 5.056 · FPIT filing 184'),('Approved','Board of Directors, 5 August 2024'),('Funding','COP 18,000,000 of a COP 32,760,000 total budget'),('Duration','12 months · closed successfully July 2025'),('Principal investigator','Elias D. Nino-Ruiz'),('Co-investigator','H. R. Peñaranda Bello'),('Institution','Universidad del Norte')])}
</div>

<div class="pdetail" id="minciencias">
  <div>
    <span class="status done">Completed</span>
    <h2 style="margin-top:14px">ExPoR2: Ensemble of models to estimate human exposure to air pollutants</h2>
    <div class="lead">
      <p>The lab was a co-investigator in the programme <em>Human exposure models to atmospheric pollution in urban areas as a decision-making tool</em> (Exposure to Pollutants Regional Research, ExPoR2), funded by Minciencias and led by Universidad EAFIT with Universidad de Antioquia and Universidad del Norte as co-executing institutions.</p>
      <p>Within the programme, the project <em>Ensemble of models to estimate human exposure to atmospheric pollutants</em> developed ensemble-based data assimilation for air-quality models in the Tropical Andes, in collaboration with the Mathematical Modelling group led by Prof. Olga Lucía Quintero Montoya at EAFIT.</p>
    </div>
    <ul class="outputs">
      <li><span>Journal paper</span><a href="https://doi.org/10.1007/s10596-021-10035-4">An efficient ensemble Kalman Filter implementation via shrinkage covariance matrix estimation: exploiting prior knowledge, Computational Geosciences (2021)</a></li>
      <li><span>Journal paper</span><a href="https://doi.org/10.3390/s20030877">A Maximum Likelihood Ensemble Filter via a Modified Cholesky Decomposition for Non-Gaussian Data Assimilation, Sensors (2020)</a></li>
      <li><span>Event</span><a href="../talks/#workshop">3rd International Workshop on Data Assimilation</a>, organised as part of the programme</li>
    </ul>
  </div>
  {facts([('Funder','Ministerio de Ciencia, Tecnología e Innovación (Minciencias)'),('Programme','ExPoR2 · SIGP 68747 · COP 1,635,189,082'),('Project','SIGP 68790 · COP 389,949,080'),('Contract','No. 936-2019, 30 December 2019'),('Type','Research and development · external funding'),('Period','Started January 2020 · completed'),('Lead institution','Universidad EAFIT (Medellín)'),('Co-executing','Universidad de Antioquia · Universidad del Norte'),('Lab role','Co-investigator')])}
</div>


</div></section>'''
write('projects/index.html', shell('Projects & funding: AML-CS', projects, 'Projects', depth=1))


# ---------------------------------------------------------------- SOFTWARE
teda_methods = [
 ('AnalysisEnKF','EnKF with the full covariance matrix','Evensen (2009)'),
 ('AnalysisEnKFNaive','EnKF via an iterative Sherman-Morrison formula','Nino-Ruiz, Sandu, Anderson (2015)'),
 ('AnalysisEnKFCholesky','EnKF via Cholesky decomposition','Mandel (2006)'),
 ('AnalysisEnKFModifiedCholesky','EnKF via modified Cholesky decomposition','Nino-Ruiz, Sandu, Deng (2018)'),
 ('AnalysisEnKFShrinkagePrecision','EnKF with shrinkage precision matrix','Nino-Ruiz, Sandu (2015)'),
 ('AnalysisEnKFBLoc','EnKF with B-localization','Greybush et al. (2011)'),
 ('AnalysisEnSRF','Ensemble square root filter','Tippett et al. (2003)'),
 ('AnalysisETKF','Ensemble transform Kalman filter','Bishop, Etherton, Majumdar (2001)'),
 ('AnalysisLETKF','Local ensemble transform Kalman filter','Hunt, Kostelich, Szunyogh (2007)'),
 ('AnalysisLEnKF','Local ensemble Kalman filter','Ott et al. (2004)'),
]
mrows = ''.join(f'<tr><td><code>{c}</code></td><td>{d}</td><td>{r}</td></tr>' for c,d,r in teda_methods)
sw = pagehead('Software', 'Open-source code from the lab, each package documented in a peer-reviewed paper. If you use it, please cite the paper: every page below gives the reference.', 'Software',
  '<div><b>6</b>Packages</div><div><b>6</b>Papers</div><div><b>10</b>Ensemble methods in TEDA</div>') + f"""
<section style="padding:64px 0"><div class="wrap">
  <div class="feat" id="pyteda">
    <figure style="background:var(--navy);border-color:var(--navy)"><img src="../assets/img/figures/pyteda-web-arch.svg" alt="Architecture of PyTEDA-web: React front end, FastAPI back end, PostgreSQL, and TEDA with external models"><figcaption style="color:#9FC2E0">PyTEDA-web: a React front end, a FastAPI back end that streams results, a PostgreSQL store, and TEDA doing the assimilation with Lorenz-96 built in and QG-Python and swesphere as external models.</figcaption></figure>
    <div>
      <span class="status">Web platform · React + FastAPI · 2026</span>
      <h3 style="margin-top:14px">PyTEDA-web</h3>
      <div class="meta">Nino-Ruiz, E. D. · SoftwareX 34, 102738 · 2026</div>
      <p>The web interface of TEDA. Configure an ensemble data assimilation experiment in the browser, launch it, watch the error curves arrive in real time, and keep every run in a database so methods can be compared later or exported as CSV.</p>
      <p style="margin:0"><a class="btn primary" href="pyteda/">About PyTEDA-web</a> &nbsp; <a class="btn dark" href="https://github.com/enino84/pyteda-web">GitHub</a> &nbsp; <a class="btn ghost" style="border-color:var(--rule);color:var(--navy)" href="https://doi.org/10.1016/j.softx.2026.102738">Paper</a></p>
    </div>
  </div>

  <div class="feat" id="qg-python" style="margin-top:72px">
    <figure><picture><source srcset="../assets/img/figures/qg-model.webp" type="image/webp"><img src="../assets/img/figures/qg-model.jpg" alt="1.5-layer quasi-geostrophic model: potential vorticity and streamfunction"></picture><figcaption>QG-Python running the 1.5-layer quasi-geostrophic model on a 193 × 193 grid: potential vorticity (left) and streamfunction (right).</figcaption></figure>
    <div>
      <span class="status">Model · Python · 2026</span>
      <h3 style="margin-top:14px">QG-Python</h3>
      <div class="meta">Nino-Ruiz, E. D. · Geoscience Data Journal 13, e70107 · 2026 · <code>pip install qg-python</code></div>
      <p>A reproducible Python port of the 1.5-layer quasi-geostrophic model QG-C, with a direct sparse Helmholtz solver, RK4, Dormand-Prince and Leapfrog (RA and RAW filters) integrators under one API, and diagnostics for the linearized operator, its eigenspectrum and the maximum Lyapunov exponent. Comes with a published stability and filter sensitivity dataset.</p>
      <p style="margin:0"><a class="btn primary" href="qg-python/">About QG-Python</a> &nbsp; <a class="btn dark" href="https://github.com/enino84/qg-leapfrog-stability">GitHub</a> &nbsp; <a class="btn ghost" style="border-color:var(--rule);color:var(--navy)" href="https://pypi.org/project/qg-python/">PyPI</a> &nbsp; <a class="btn ghost" style="border-color:var(--rule);color:var(--navy)" href="https://doi.org/10.1002/gdj3.70107">Paper</a></p>
    </div>
  </div>

  <div class="feat" id="swesphere" style="margin-top:72px">
    <figure><picture><source srcset="../assets/img/figures/swesphere-globes.webp" type="image/webp"><img src="../assets/img/figures/swesphere-globes.jpg" alt="Shallow-water model on the sphere: zonal wind, meridional wind and depth anomaly of the two_jets regime"></picture><figcaption>The <code>two_jets</code> regime of swesphere: zonal wind, meridional wind, and the departure of the fluid depth from its zonal mean, drawn as relief.</figcaption></figure>
    <div>
      <span class="status">Model · Python · 2026</span>
      <h3 style="margin-top:14px">swesphere</h3>
      <div class="meta">Nino-Ruiz, E. D. · SoftwareX, submitted · 2026 · <code>pip install swesphere</code></div>
      <p>Shallow-water equations on the rotating sphere: a small geophysical flow for numerical experiments, verified against the standard test cases and reproducible from a container. Three documented regimes, a state-vector interface any external program can drive, and a pluggable time integrator. About two seconds per model day on one core.</p>
      <p style="margin:0"><a class="btn primary" href="swesphere/">About swesphere</a> &nbsp; <a class="btn dark" href="https://github.com/enino84/swesphere">GitHub</a> &nbsp; <a class="btn ghost" style="border-color:var(--rule);color:var(--navy)" href="https://pypi.org/project/swesphere/">PyPI</a></p>
    </div>
  </div>
</div></section>

<section class="tint" id="teda"><div class="wrap">
  <div class="sec-head"><h2>TEDA</h2><p>A lightweight, object-oriented Python toolbox for ensemble-based data assimilation. TEDA implements the filters and the Lorenz-96 model; larger models come from separate packages, <a href="qg-python/">QG-Python</a> and <a href="swesphere/">swesphere</a>, through the same state-vector interface. <code>pip install pyteda</code></p></div>
  <div class="two" style="align-items:start">
    <div class="prose">
      <h3 style="margin-top:0">How easy is it to use?</h3>
      <pre><code>from analysis.analysis_enkf_modified_cholesky \\
    import AnalysisEnKFModifiedCholesky

model = Lorenz96()
background = Background(model, ensemble_size=20)
analysis = AnalysisEnKFModifiedCholesky(model, r=2)
observation = Observation(m=32, std_obs=0.01)

params = {{'obs_freq': 0.1,
          'obs_times': 10,
          'inf_fact': 1.04}}
simulation = Simulation(model, background,
                        analysis, observation,
                        params=params)
simulation.run()

# background and analysis errors per step
errb, erra = simulation.get_errors()</code></pre>
      <p>A model is anything with a state vector and a <code>propagate</code> call, so the same filters run on Lorenz-96, on the quasi-geostrophic model of QG-Python and on the shallow-water sphere of swesphere without changing a line of the assimilation code.</p>
      <p style="margin:0 0 22px"><a class="btn dark" href="https://github.com/enino84/TEDA">GitHub</a> &nbsp; <a class="btn primary" href="https://doi.org/10.1016/j.softx.2025.102297">Paper, SoftwareX 2025</a> &nbsp; <a class="btn ghost" style="border-color:var(--rule);color:var(--navy)" href="https://doi.org/10.1007/978-3-031-08760-8_60">ICCS 2022</a></p>
      <div class="cite"><p><b>If you use TEDA, please cite</b></p><p>Nino-Ruiz, E. D. (2025). TEDA: A lightweight Python framework for educational data assimilation. <i>SoftwareX</i>, 31, 102297. <a href="https://doi.org/10.1016/j.softx.2025.102297">doi:10.1016/j.softx.2025.102297</a></p><p style="margin:0">Nino-Ruiz, E. D., &amp; Valbuena, S. R. (2022). TEDA: A computational toolbox for teaching ensemble based data assimilation. In <i>Computational Science, ICCS 2022</i>, LNCS 13353. Springer. <a href="https://doi.org/10.1007/978-3-031-08760-8_60">doi:10.1007/978-3-031-08760-8_60</a></p></div>
    </div>
    <div class="prose" style="max-width:none">
      <h3 style="margin-top:0">Supported methods</h3>
      <table><thead><tr><th>Class</th><th>Method</th><th>Reference</th></tr></thead><tbody>{mrows}</tbody></table>
    </div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="sec-head"><h2>Research packages</h2><p>Code we use in our own experiments, packaged for reuse.</p></div>
  <div class="projects">
    <div class="proj" id="amlcs-da">
      <div class="funder">Research package · Python · SoftwareX 2023</div>
      <h3>AMLCS-DA</h3>
      <p>Data assimilation for atmospheric general circulation models. This is the package the lab uses for experiments with the SPEEDY model at near-operational resolutions, including ensemble-based methods for its leapfrog integration scheme.</p>
      <div class="row"><a href="https://github.com/enino84/AMLCS"><b>GitHub</b></a><a href="https://doi.org/10.1016/j.softx.2023.101374"><b>Paper</b></a><a href="https://doi.org/10.1002/qj.4424"><b>QJRMS 2023</b></a></div>
    </div>
    <div class="proj amber" id="mcholesky">
      <div class="funder">Statistical package · SoftwareX 2025</div>
      <h3>Precision matrices via modified Cholesky decomposition</h3>
      <p>The <code>aml_pred_assim</code> package estimates precision (inverse covariance) matrices from small samples in high dimensions via a modified Cholesky decomposition. It downloads climate fields from the Copernicus Climate Data Store, builds the predecessor structure of each grid point and fits the sparse factors with ridge regression, saving everything to NetCDF.</p>
      <div class="row"><a href="https://github.com/Dysaca22/aml_pred_assim"><b>GitHub</b></a><a href="https://github.com/Dysaca22/aml_pred_assim/blob/main/Modules_Guide.md"><b>Modules guide</b></a><a href="https://doi.org/10.1016/j.softx.2025.102125"><b>Paper</b></a></div>
    </div>
  </div>
</div></section>"""
write('software/index.html', shell('Software · AML-CS', sw, 'Software', depth=1))

# PyTEDA dedicated page
pyteda_api = [
 ('GET /api/methods','the assimilation methods available, with their parameters'),
 ('GET /api/models','the models the server can run: Lorenz-96 (built in), QG-Python and swesphere when installed'),
 ('POST /api/runs','create a run: model, method instances (for example LETKF with r = 1 and r = 2), ensemble size, observation setup, seed'),
 ('GET /api/runs','every run stored in the database, with its configuration and status'),
 ('GET /api/runs/{id}','one run and its results'),
 ('GET /api/runs/{id}/stream','Server-Sent Events: background and analysis errors per assimilation step while the run is going'),
 ('GET /api/runs/{id}/csv','download the results as CSV'),
]
prow = ''.join(f'<tr><td><code>{a}</code></td><td>{d}</td></tr>' for a, d in pyteda_api)
pyteda = f"""
<div class="pagehead" style="padding-bottom:0"><div class="wrap" style="display:block">
  <div class="crumb"><a href="../../">Home</a> / <a href="../">Software</a> / PyTEDA-web</div>
  <h1>PyTEDA-web</h1>
  <p style="max-width:62ch">The web interface of TEDA: set up an ensemble data assimilation experiment in the browser, run it on the server, watch the error curves arrive live, and keep every run to compare later.</p>
  <div class="hero-media" style="background:transparent;box-shadow:none;padding:0;border-radius:0;max-width:1060px"><img src="../../assets/img/figures/pyteda-web-arch.svg" alt="Architecture of PyTEDA-web"></div>
</div></div>

<section style="padding-top:40px"><div class="wrap"><div class="prose" style="max-width:76ch;margin:0 auto">
    <p style="font-family:var(--display);font-size:13px;color:var(--muted);text-align:left;margin:0 0 8px">Above: how a run travels through PyTEDA-web. The browser talks to a FastAPI back end; TEDA does the assimilation; the models are Lorenz-96 inside TEDA, or QG-Python and swesphere installed next to it; PostgreSQL keeps every run.</p>

    <h2 style="margin-top:8px">What it is</h2>
    <p>TEDA is a Python library: you write a script, run it, and plot the errors. PyTEDA-web puts the same experiments behind a web page. You pick a model, one or more method instances (the same filter with different localization radii, say), an ensemble size, an observation network and a seed, and launch the run. The back end executes it with TEDA and streams the background and analysis errors to the browser step by step, so you see the filters diverge or converge while they run.</p>
    <p>Nothing is lost when the page closes. Each run, its configuration and its results go to a PostgreSQL database, so a benchmark done today can be reopened, compared with another one, or downloaded as CSV weeks later.</p>

    <h2>Models</h2>
    <p>TEDA ships the Lorenz-96 system (40 variables, forcing F = 8), which is what the public demo runs. Larger models are not part of TEDA: they are separate packages that expose the same interface, a state vector and a <code>propagate(x, [t0, t1])</code> call. Two are available today, both from this lab:</p>
    <ul>
      <li><a href="../qg-python/">QG-Python</a>: the 1.5-layer quasi-geostrophic model, 97 &times; 97 by default, with RK4 and Leapfrog integrators.</li>
      <li><a href="../swesphere/">swesphere</a>: the shallow-water equations on the rotating sphere, 66 &times; 132 and three fields, with documented flow regimes.</li>
    </ul>
    <p>Install either one in the back end environment and it appears in the model list.</p>

    <h2>Methods</h2>
    <p>Every ensemble-based method of TEDA can be run: the stochastic EnKF, its Cholesky and modified Cholesky variants, the shrinkage precision estimator, B-localization, EnSRF, ETKF, LETKF and LEnKF. A run can hold several instances of a method with different parameters, which is how the platform is used for benchmarking.</p>
</div></div></section>

<section class="tint"><div class="wrap">
  <div class="sec-head"><h2>Functionality</h2><p>The front end uses the same HTTP API that scripts can call. These are the entry points of the back end.</p></div>
  <div class="prose" style="max-width:none">
    <table class="api"><thead><tr><th>Endpoint</th><th>What it does</th></tr></thead><tbody>{prow}</tbody></table>
    <p style="font-family:var(--display);font-size:13px;color:var(--muted);text-align:left">The interactive documentation of the API is served by FastAPI at <code>/docs</code> once the back end is running.</p>
  </div>
</div></section>

<section><div class="wrap"><div class="prose" style="max-width:76ch;margin:0 auto">
    <h2 style="margin-top:0">How it is put together</h2>
    <ul>
      <li><b>Front end</b>: React 18 with Vite, charts in Plotly.js, served by Nginx.</li>
      <li><b>Back end</b>: FastAPI in Python. Creates runs, executes them through TEDA and streams results over Server-Sent Events.</li>
      <li><b>Compute</b>: the <code>pyteda</code> package (filters and Lorenz-96) plus any model package installed next to it.</li>
      <li><b>Storage</b>: PostgreSQL through asyncpg, holding runs, method instances and results.</li>
      <li><b>Deployment</b>: three Docker Compose services, <code>frontend</code>, <code>backend</code> and <code>postgres</code>.</li>
    </ul>

    <h2>Running it</h2>
    <pre><code>git clone https://github.com/enino84/pyteda-web
cd pyteda-web
docker compose up --build        # then open http://localhost:3000</code></pre>
    <p>For development with hot reload, start only <code>postgres</code> and <code>backend</code> with Docker Compose, then <code>npm install &amp;&amp; npm run dev</code> inside <code>frontend/</code> (served at <code>http://localhost:5173</code>).</p>

    <h2>Papers and how to cite</h2>
    <p>If PyTEDA-web is useful in your work, we would appreciate a citation. The platform paper describes the architecture; the TEDA papers describe the assimilation library it runs.</p>
    <div class="cite">
      <p><b>PyTEDA-web</b></p>
      <p>Nino-Ruiz, E. D. (2026). PyTEDA-web: A FastAPI platform for interactive data assimilation benchmarking with real-time streaming and persistent experiment tracking. <i>SoftwareX</i>, 34, 102738. <a href="https://doi.org/10.1016/j.softx.2026.102738">doi:10.1016/j.softx.2026.102738</a></p>
      <pre><code>@article{{ninoruiz2026pytedaweb,
  title   = {{PyTEDA-web: A FastAPI platform for interactive data assimilation
             benchmarking with real-time streaming and persistent experiment tracking}},
  author  = {{Nino-Ruiz, Elias D.}},
  journal = {{SoftwareX}},
  volume  = {{34}},
  pages   = {{102738}},
  year    = {{2026}},
  doi     = {{10.1016/j.softx.2026.102738}}
}}</code></pre>
    </div>
    <div class="cite">
      <p><b>TEDA</b></p>
      <p>Nino-Ruiz, E. D. (2025). TEDA: A lightweight Python framework for educational data assimilation. <i>SoftwareX</i>, 31, 102297. <a href="https://doi.org/10.1016/j.softx.2025.102297">doi:10.1016/j.softx.2025.102297</a></p>
      <p style="margin:0">Nino-Ruiz, E. D., &amp; Valbuena, S. R. (2022). TEDA: A computational toolbox for teaching ensemble based data assimilation. In <i>Computational Science, ICCS 2022</i>, Lecture Notes in Computer Science 13353. Springer. <a href="https://doi.org/10.1007/978-3-031-08760-8_60">doi:10.1007/978-3-031-08760-8_60</a></p>
    </div>
  </div>
  <div style="max-width:76ch;margin:44px auto 0">{facts([('Package','PyTEDA-web'),('Type','Web platform · React, FastAPI, PostgreSQL'),('Runs','TEDA (<code>pip install pyteda</code>)'),('Models','Lorenz-96 built in · QG-Python · swesphere'),('Paper','SoftwareX 34, 102738 (2026)'),('Author','Elias D. Nino-Ruiz'),('Code','github.com/enino84/pyteda-web'),('License','Open source')])}</div>
  <p style="max-width:76ch;margin:28px auto 0"><a class="btn dark" href="https://github.com/enino84/pyteda-web">GitHub</a> &nbsp; <a class="btn primary" href="https://doi.org/10.1016/j.softx.2026.102738">Paper, SoftwareX 2026</a></p>
</div></section>
"""
write('software/pyteda/index.html', shell('PyTEDA-web · AML-CS', pyteda, 'Software', depth=2))


# QG-Python dedicated page
qg_api = [
 ('QGParams(...)','all parameters as a dataclass: grid (<code>mrefin</code>, 6 gives 97 &times; 97), physics (<code>rkb, rkh, rkh2, f, r, a, k</code>), time integration (<code>scheme, dt, tend, dtout</code>), Leapfrog filter (<code>ra_alpha, raw_filter</code>) and output (<code>outfname, save_q</code>). Defaults are those of QG-C.'),
 ('QGParams.from_file("run.prm")','the same parameters read from a QG-C style parameter file'),
 ('QGModel(prm)','builds the model: assembles the Helmholtz operator once and factorizes it (SuperLU)'),
 ('model.run(ic, **kw)','integrates from <code>t = 0</code> to <code>tend</code>, saves a record every <code>dtout</code> to <code>outfname</code> (.npz, or .nc when netCDF4 is installed) and returns <code>(psi, q)</code>'),
 ('ic = "zero" | "fourier" | "vortex" | "restart"','initial condition: rest, a seeded Fourier perturbation (<code>amplitude, kmax, seed</code>), a vortex, or a record of a previous run (<code>fname, record</code>)'),
 ('scheme = "rk4" | "dp5" | "leapfrog" | "order2" | "order1"','the time integrator; with <code>leapfrog</code>, <code>ra_alpha</code> sets the filter strength and <code>raw_filter=True</code> switches from RA to RAW'),
 ('model.set_ic(kind, **kw)','set the state without running, for custom loops'),
 ('model.psi, model.q, model.t','the current streamfunction, potential vorticity and time'),
 ('qg-python --help','the same model from the command line; this is what <code>run_all.sh</code> calls'),
]
qrow = ''.join(f'<tr><td><code>{a}</code></td><td>{d}</td></tr>' for a, d in qg_api)
qg_diag = [
 ('analysis/jacobian_spectrum.py','builds the sparse Jacobian of the right-hand side at an equilibrium state by finite differences and computes its leading eigenvalues with ARPACK; compares them with the von Neumann bounds'),
 ('analysis/stability_regions.py','draws the stability regions of RK4, dp5 and Leapfrog in the <i>z</i>-plane and overlays the scaled eigenvalues'),
 ('analysis/lyapunov.py','the Benettin algorithm: maximum Lyapunov exponent, its convergence trace and the Lyapunov time'),
 ('analysis/uncertainty.py','kinetic energy, enstrophy, energy spectra and KL divergences across schemes'),
 ('analysis/plot_alpha_sensitivity.py','the filter sensitivity sweep over the RA strength &alpha;'),
 ('qg_viewer.py','interactive viewer of the .npz records (needs matplotlib)'),
]
drow = ''.join(f'<tr><td><code>{a}</code></td><td>{d}</td></tr>' for a, d in qg_diag)
qg = f"""
<div class="pagehead"><div class="wrap" style="display:block">
  <div class="crumb"><a href="../../">Home</a> / <a href="../">Software</a> / QG-Python</div>
  <h1>QG-Python</h1>
  <p style="max-width:62ch">A reproducible 1.5-layer quasi-geostrophic model in Python: a direct sparse Helmholtz solver, RK4, Dormand-Prince and Leapfrog integrators under one API, and the diagnostics that tell you how stable and how predictable the flow is.</p>
</div></div>

<section style="padding:56px 0 0"><div class="wrap">
  <figure class="plate"><picture><source srcset="../../assets/img/figures/qg-model.webp" type="image/webp"><img src="../../assets/img/figures/qg-model.jpg" alt="1.5-layer quasi-geostrophic model: potential vorticity and streamfunction on a 193 by 193 grid"></picture><figcaption>QG-Python at mrefin = 7 (193 &times; 193). Potential vorticity <i>q</i> on the left, streamfunction <i>&psi;</i> on the right, in the statistically stationary turbulent regime.</figcaption></figure>
</div></section>

<section style="padding-top:40px"><div class="wrap"><div class="prose" style="max-width:76ch;margin:0 auto">
    <p><span class="install">pip install qg-python</span></p>
    <h2 style="margin-top:8px">What it is</h2>
    <p>The 1.5-layer quasi-geostrophic model is the classic testbed for mesoscale ocean variability, Rossby waves, the inverse energy cascade and ensemble data assimilation. QG-Python is a faithful port of the QG-C model of Sakov (2024) in which the legacy Fortran multi-grid Helmholtz solver is replaced by a direct sparse LU factorization (SuperLU through SciPy). The streamfunction inversion is then exact to machine precision and deterministic, so the only numerical error left is the one introduced by the time integrator, which is exactly what the package is built to measure.</p>
    <p>The integrators are exposed under a single API: the classical fourth-order Runge-Kutta scheme, the Dormand-Prince scheme, and the Leapfrog scheme with the Robert-Asselin (RA) or the Robert-Asselin-Williams (RAW) filter. Analysis modules compute the linearized operator, its leading eigenspectrum and the maximum Lyapunov exponent. The default configuration is the 97 &times; 97 grid of QG-C (mrefin = 6, 9,025 interior degrees of freedom), unchanged, so results are comparable with the body of prior work that uses QG-C as a dynamical core.</p>

    <h2>What the dataset says</h2>
    <ul>
      <li>The classical von Neumann bound on the Leapfrog time step is resolution-dependent: at mrefin = 6 it underestimates the true stability limit by a factor of 13.7, at mrefin = 5 it overestimates it by 1.54.</li>
      <li>The maximum Lyapunov exponent of QG-C is &sigma;<sub>1</sub> = 0.03178, a Lyapunov time of 31.5 time units, beyond which trajectory-based comparison of schemes is meaningless and only statistics can be compared.</li>
      <li>The RA filter reduces kinetic energy by about 21% and enstrophy by about 46% relative to RK4; the RAW filter brings both biases under 4% at the same cost, and is the recommended drop-in replacement for long integrations.</li>
    </ul>
</div></div></section>

<section class="tint"><div class="wrap">
  <div class="sec-head"><h2>API</h2><p>One module, <code>qg_model</code>, on top of NumPy and SciPy. A run is a parameter object, a model and one call.</p></div>
  <div class="prose" style="max-width:none">
    <pre><code>from qg_model import QGModel, QGParams

prm = QGParams(mrefin=6,                 # 97 x 97
               scheme='leapfrog', dt=1.0, tend=110000, dtout=40,
               ra_alpha=0.1, raw_filter=True,
               outfname='qg_lf_raw.npz', save_q=True)

model = QGModel(prm)                     # factorizes the Helmholtz operator once
psi, q = model.run('restart', fname='qg_fourier.npz', record=-1)</code></pre>
    <table class="api"><thead><tr><th>Call</th><th>What it gives you</th></tr></thead><tbody>{qrow}</tbody></table>
    <h3>Diagnostics</h3>
    <p>The stability and predictability analysis of the paper lives in the <code>analysis/</code> scripts of the repository, which import the same model.</p>
    <table class="api"><thead><tr><th>Script</th><th>What it computes</th></tr></thead><tbody>{drow}</tbody></table>
  </div>
</div></section>

<section><div class="wrap"><div class="prose" style="max-width:76ch;margin:0 auto">
    <h2 style="margin-top:0">Getting it</h2>
    <pre><code>pip install qg-python            # the model: numpy and scipy only
pip install "qg-python[all]"     # plus matplotlib (viewer) and netCDF4 (.nc output)</code></pre>
    <p>The package installs the <code>qg_model</code> module and the <code>qg-python</code> command. The experiments of the paper, the analysis scripts and the reproducer live in the repository; the Zenodo archive is the authoritative citation target and also holds the simulation outputs (equilibrium restart fields at both resolutions, eigenvalue clouds, the Benettin trace and the time-resolved diagnostics of every run).</p>

    <h2>Reproducing the paper</h2>
    <p>One command regenerates every experiment: the spin-up from rest, the RK4 reference run, the LF + RA and LF + RAW runs, the &alpha; sensitivity sweep over {{0.05, 0.10, 0.20, 0.40}}, the eigenspectra at both resolutions, the Lyapunov estimate and all the figures. About 4 to 5 hours on one laptop core, no GPU, bitwise reproducible given the same NumPy, SciPy and ARPACK versions. Each step can also be run on its own.</p>
    <pre><code>git clone https://github.com/enino84/qg-leapfrog-stability
cd qg-leapfrog-stability
bash run_all.sh</code></pre>

    <h2>Paper and how to cite</h2>
    <p>If you use QG-Python or the dataset, please cite the Data Services Article and the Zenodo record.</p>
    <div class="cite">
      <p>Nino-Ruiz, E. D. (2026). QG-Python: A reproducible 1.5-layer quasi-geostrophic modelling service with direct sparse solvers, spectral stability diagnostics and filter sensitivity data. <i>Geoscience Data Journal</i>, 13, e70107. <a href="https://doi.org/10.1002/gdj3.70107">doi:10.1002/gdj3.70107</a></p>
      <p>Nino-Ruiz, E. D. (2026). QG-Python: a reproducible 1.5-layer quasi-geostrophic modelling service with spectral stability and filter sensitivity diagnostics (Version 1.0) [Software and dataset]. Zenodo. <a href="https://doi.org/10.5281/zenodo.22168803">doi:10.5281/zenodo.22168803</a></p>
      <pre><code>@article{{ninoruiz2026qgpython,
  title   = {{QG-Python: A reproducible 1.5-layer quasi-geostrophic modelling service
             with direct sparse solvers, spectral stability diagnostics and filter
             sensitivity data}},
  author  = {{Nino-Ruiz, Elias D.}},
  journal = {{Geoscience Data Journal}},
  volume  = {{13}},
  pages   = {{e70107}},
  year    = {{2026}},
  doi     = {{10.1002/gdj3.70107}}
}}</code></pre>
    </div>
  </div>
  <div style="max-width:76ch;margin:44px auto 0">{facts([('Package','qg-python 1.0.0 on PyPI · module <code>qg_model</code>'),('Type','Model · Python · NumPy, SciPy (SuperLU, ARPACK)'),('Default grid','97 &times; 97 (mrefin = 6), 9,025 interior points'),('Integrators','RK4 · Dormand-Prince · Leapfrog + RA · Leapfrog + RAW'),('Diagnostics','Jacobian, eigenspectrum, Lyapunov exponent'),('Paper','Geoscience Data Journal 13, e70107 (2026)'),('Dataset','Zenodo 10.5281/zenodo.22168803'),('Author','Elias D. Nino-Ruiz'),('Code','github.com/enino84/qg-leapfrog-stability'),('License','MIT (code) · CC-BY 4.0 (data)')])}</div>
  <p style="max-width:76ch;margin:28px auto 0"><a class="btn dark" href="https://github.com/enino84/qg-leapfrog-stability">GitHub</a> &nbsp; <a class="btn primary" href="https://pypi.org/project/qg-python/">PyPI</a> &nbsp; <a class="btn ghost" style="border-color:var(--rule);color:var(--navy)" href="https://doi.org/10.1002/gdj3.70107">Paper</a> &nbsp; <a class="btn ghost" style="border-color:var(--rule);color:var(--navy)" href="https://doi.org/10.5281/zenodo.22168803">Zenodo</a></p>
</div></section>
"""
write('software/qg-python/index.html', shell('QG-Python · AML-CS', qg, 'Software', depth=2))




# swesphere dedicated page
swe_regimes = [
 ('waves','Rossby waves on a zonal flow, unforced','8.8 m (decaying)','42 m/s','quasi-linear; the filter is the only sink'),
 ('one_jet','Galewsky jet at 45&deg;N + relaxation of the zonal mean','124 &plusmn; 13 m','76 m/s','stationary, fairly regular eddies in the north'),
 ('two_jets','Galewsky jets at &plusmn;45&deg; + the same relaxation','156 &plusmn; 13 m','76 m/s','stationary irregular turbulence in both hemispheres'),
]
srows = ''.join(f'<tr><td><code>{n}</code></td><td>{w}</td><td>{e}</td><td>{u}</td><td>{d}</td></tr>' for n,w,e,u,d in swe_regimes)

swesphere = f"""
<div class="pagehead" style="padding-bottom:48px"><div class="wrap" style="display:block">
  <div class="crumb"><a href="../../">Home</a> / <a href="../">Software</a> / swesphere</div>
  <h1>swesphere</h1>
  <p style="max-width:62ch">Shallow-water equations on the rotating sphere: a geophysical flow small enough to experiment with, documented enough to compare against, and reproducible from a container.</p>
  <div class="hero-media" style="background:transparent;box-shadow:none;padding:0;border-radius:0;max-width:1060px"><picture><source srcset="../../assets/img/figures/swesphere-globes-dark.webp" type="image/webp"><img src="../../assets/img/figures/swesphere-globes-dark.png" alt="Zonal wind, meridional wind and depth anomaly of the two_jets regime on the sphere"></picture></div>
</div></div>

<section style="padding-top:40px"><div class="wrap">
  <div class="prose" style="max-width:76ch;margin:0 auto">
    <p style="font-family:var(--display);font-size:13px;color:var(--muted);text-align:left;max-width:76ch;margin:0 auto 8px">Above: a state of the <code>two_jets</code> record. Zonal wind, meridional wind, and the departure of the depth from its zonal mean drawn as relief (exaggerated). The polar caps under the sponge are grey.</p>

    <p><span class="install">pip install swesphere</span></p>
    <h2 style="margin-top:8px">What it is</h2>
    <p>The shallow-water equations on a sphere are the smallest system that carries the ingredients of large-scale atmospheric flow: a balance relation between wind and mass, fast gravity waves alongside slow balanced motion, and barotropic instability that sustains turbulence. swesphere solves them with vector-invariant momentum equations and a flux-form continuity equation, on a regular latitude-longitude grid with an exact zonal derivative by FFT, second-order centred meridional differences and fourth-order Runge-Kutta stepping. Dissipation is an exponential filter in spherical harmonics plus a sponge on the wind at the polar caps.</p>
    <p>At the default truncation the grid is 66 &times; 132 and the state has 26,136 variables, which integrates in about two seconds per model day on one core: small enough for hundreds of forecasts on a workstation, large enough to behave like the atmosphere.</p>

  </div></div></section>

<section class="tint"><div class="wrap">
  <div class="sec-head"><h2>How it is put together</h2><p>One object composes five small modules and exposes the state as a vector. Presets configure it, helper modules measure it, and anything outside drives it through the same three calls.</p></div>
  <div style="background:#fff;border:1px solid var(--rule);border-radius:14px;padding:28px 24px;overflow-x:auto">
  <svg viewBox="0 0 980 470" width="100%" style="min-width:680px;display:block" xmlns="http://www.w3.org/2000/svg" font-family="Sora, system-ui, sans-serif" role="img" aria-label="Architecture of swesphere">
    <defs>
      <marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 0 L 10 5 L 0 10 z" fill="#1F5FA8"/>
      </marker>
      <style>
        .bx{{fill:#fff;stroke:#D6E3EE;stroke-width:1.5;rx:10}}
        .t{{font-size:15px;font-weight:700;fill:#0F2B4C}}
        .s{{font-size:11.5px;fill:#5B6F84}}
        .c{{font-size:11.5px;fill:#1B3A5C;font-family:ui-monospace,SFMono-Regular,Menlo,monospace}}
        .ln{{stroke:#1F5FA8;stroke-width:1.6;fill:none;marker-end:url(#ar)}}
      </style>
    </defs>

    <rect x="20" y="16" width="940" height="64" rx="10" fill="#0F2B4C"/>
    <text x="490" y="42" class="t" style="fill:#fff" text-anchor="middle">Anything that drives the model</text>
    <text x="490" y="63" class="s" style="fill:#9FC2E0" text-anchor="middle">assimilation libraries (the PyTEDA adapter) &#183; your own scripts and notebooks &#183; the experiments of the paper</text>

    <rect x="20" y="132" width="210" height="104" class="bx"/>
    <text x="125" y="159" class="t" text-anchor="middle">presets</text>
    <text x="125" y="183" class="c" text-anchor="middle">waves()  one_jet()</text>
    <text x="125" y="201" class="c" text-anchor="middle">two_jets()  make()</text>
    <text x="125" y="223" class="s" text-anchor="middle">&#8594; (model, x0)</text>

    <rect x="282" y="120" width="416" height="128" rx="10" fill="#EAF3FA" stroke="#4BA2DE" stroke-width="1.8"/>
    <text x="490" y="149" class="t" text-anchor="middle">SWEModel</text>
    <text x="490" y="175" class="c" text-anchor="middle">x = [u, v, h]</text>
    <text x="490" y="196" class="c" text-anchor="middle">propagate(x, [t0, t1])</text>
    <text x="490" y="217" class="c" text-anchor="middle">pack / unpack / var_blocks</text>
    <text x="490" y="236" class="c" text-anchor="middle">interior_mask()</text>

    <rect x="750" y="132" width="210" height="104" class="bx"/>
    <text x="855" y="159" class="t" text-anchor="middle">measuring it</text>
    <text x="855" y="183" class="c" text-anchor="middle">climatology</text>
    <text x="855" y="201" class="c" text-anchor="middle">diagnostics</text>
    <text x="855" y="223" class="s" text-anchor="middle">records, scales, invariants</text>

    <rect x="20" y="320" width="176" height="126" class="bx"/>
    <text x="108" y="347" class="t" text-anchor="middle">grid</text>
    <text x="108" y="372" class="s" text-anchor="middle">lat-lon, exact</text>
    <text x="108" y="390" class="s" text-anchor="middle">zonal FFT,</text>
    <text x="108" y="408" class="s" text-anchor="middle">centred d/d&#966;</text>

    <rect x="214" y="320" width="176" height="126" class="bx"/>
    <text x="302" y="347" class="t" text-anchor="middle">dynamics</text>
    <text x="302" y="372" class="s" text-anchor="middle">vector-invariant</text>
    <text x="302" y="390" class="s" text-anchor="middle">momentum,</text>
    <text x="302" y="408" class="s" text-anchor="middle">flux-form continuity</text>

    <rect x="408" y="320" width="176" height="126" rx="10" fill="#FFF8EC" stroke="#F0A92B" stroke-width="1.6"/>
    <text x="496" y="347" class="t" text-anchor="middle">integrators</text>
    <text x="496" y="372" class="s" text-anchor="middle">registry of steppers</text>
    <text x="496" y="390" class="s" text-anchor="middle">RK4 shipped,</text>
    <text x="496" y="408" class="s" text-anchor="middle">yours plugs in here</text>

    <rect x="602" y="320" width="176" height="126" class="bx"/>
    <text x="690" y="347" class="t" text-anchor="middle">dissipation</text>
    <text x="690" y="372" class="s" text-anchor="middle">spectral filter</text>
    <text x="690" y="390" class="s" text-anchor="middle">(pyshtools),</text>
    <text x="690" y="408" class="s" text-anchor="middle">polar sponge</text>

    <rect x="796" y="320" width="164" height="126" class="bx"/>
    <text x="878" y="347" class="t" text-anchor="middle">forcing</text>
    <text x="878" y="372" class="s" text-anchor="middle">relaxation of the</text>
    <text x="878" y="390" class="s" text-anchor="middle">zonal mean</text>
    <text x="878" y="408" class="s" text-anchor="middle">(optional)</text>

    <path class="ln" d="M 490 120 L 490 92"/>
    <path class="ln" d="M 230 184 L 276 184"/>
    <path class="ln" d="M 750 184 L 704 184"/>
    <path class="ln" d="M 108 320 L 108 292 L 470 292 L 470 254"/>
    <path class="ln" d="M 302 320 L 302 292"/>
    <path class="ln" d="M 496 320 L 496 254"/>
    <path class="ln" d="M 690 320 L 690 292 L 512 292 L 512 254"/>
    <path class="ln" d="M 878 320 L 878 292 L 530 292 L 530 254"/>
  </svg>
  </div>
  <p style="font-family:var(--display);font-size:13px;color:var(--muted);margin-top:14px">The amber box is the one you are meant to replace: register a stepper in <code>INTEGRATORS</code> and it runs with the same grid, dissipation and forcing.</p>
</div></section>


<section><div class="wrap"><div class="prose" style="max-width:76ch;margin:0 auto">
    <h2>The interface</h2>
    <p>The state is a plain vector <code>x = [u, v, h]</code> and the model is a function that advances it, so an external program drives it without knowing anything about the discretization.</p>
    <pre><code>from swesphere import presets, climatology, diagnostics

model, x0 = presets.two_jets()        # 66 x 132, dt = 120 s
x1 = model.propagate(x0, [0.0, 6*3600.0])          # 6 h
u, v, h = model.unpack(x1)            # or model.var_blocks
mask = model.interior_mask()          # rows outside the polar sponge

S = climatology.build_climatology(    # 200 states, 2 days apart
        model, x0, spinup_days=40,
        n_snapshots=200, every_days=2)
scales, per_field = climatology.anomaly_scales(model, S)
print(diagnostics.invariants(model, x1))   # mass, energy, enstrophy</code></pre>

    <h2>Plugging in your own integrator</h2>
    <p>The right-hand side is published and the time stepper is looked up in a registry, so a new scheme runs with the same grid, filter, sponge and forcing as the shipped Runge-Kutta, and is measured by the same experiments: order of convergence, conservation of the invariants, largest stable step, cost per model day and the eddy amplitude it sustains.</p>
    <pre><code>from swesphere.integrators import INTEGRATORS

def euler(rhs, u, v, h, dt):     # rhs(u,v,h) -&gt; tendencies
    du, dv, dh = rhs(u, v, h)
    return u + dt*du, v + dt*dv, h + dt*dh

INTEGRATORS["euler"] = euler
model, x0 = presets.two_jets(scheme="euler", dt=30.0)</code></pre>
    <p><code>swesphere.dynamics.rhs(u, v, h, grid)</code> is the physics alone; <code>model.rhs(u, v, h)</code> adds the forcing of the preset.</p>


    <h2>API</h2>
    <p>Everything is importable and callable directly; the Docker services are only how the experiments of the paper are reproduced. These are the entry points.</p>
    <table><thead><tr><th>Call</th><th>What it gives you</th></tr></thead><tbody><tr><td><code>presets.waves()<br>presets.one_jet(tau_days=5, h0=1e4)<br>presets.two_jets(...)<br>presets.make(name, **overrides)</code></td><td>a configured model and its initial state, <code>(model, x0)</code>. Any keyword overrides the defaults: <code>LMAX</code>, <code>dt</code>, <code>filter_every</code>, <code>scheme</code>, <code>n_pole_rows</code>.</td></tr><tr><td><code>model.propagate(x0, [t0, t1])</code></td><td>integrate the state vector from <code>t0</code> to <code>t1</code> (seconds). <code>just_final_state=False</code> returns every step.</td></tr><tr><td><code>model.pack(u, v, h)<br>model.unpack(x)</code></td><td>between the three fields and the state vector.</td></tr><tr><td><code>model.var_blocks<br>model.field_size, model.dim<br>model.Nlat, model.Nlon</code></td><td>the slice of each field in the vector, and the sizes.</td></tr><tr><td><code>model.interior_mask()</code></td><td>boolean mask of the rows outside the polar sponge: the part of the domain meant to be used.</td></tr><tr><td><code>model.initial_condition(kind, seed=0, **kw)</code></td><td><code>'rossby'</code> (add <code>perturbed=True</code> for a seeded perturbation), <code>'tc2'</code>, <code>'galewsky'</code>.</td></tr><tr><td><code>model.rhs(u, v, h)<br>dynamics.rhs(u, v, h, grid)</code></td><td>the tendencies with and without the forcing of the preset.</td></tr><tr><td><code>dynamics.relative_vorticity(u, v, grid)<br>dynamics.divergence(u, v, grid)</code></td><td>diagnostics on the fields.</td></tr><tr><td><code>climatology.build_climatology(model, x0, spinup_days, n_snapshots, every_days)</code></td><td>a record of states as a <code>(n, dim)</code> array.</td></tr><tr><td><code>climatology.anomaly_scales(model, S)<br>climatology.lag_correlation(model, S, lag=1, field='h')</code></td><td>the scale of the departures from the record mean, and how fast the record decorrelates.</td></tr><tr><td><code>diagnostics.invariants(model, x, interior=False)</code></td><td>global mass, total energy and potential enstrophy.</td></tr><tr><td><code>diagnostics.error_norms(model, x, x_ref, field='h')</code></td><td>normalized l1, l2 and l-infinity errors.</td></tr><tr><td><code>INTEGRATORS[name] = stepper</code></td><td>register a time-stepping scheme; pass <code>scheme=name</code> to a preset.</td></tr></tbody></table>
    <p>The state vector is <code>x = [u, v, h]</code>, each field flattened row-major from north to south on a grid of <code>2(LMAX+1)</code> by <code>4(LMAX+1)</code> points. Time is in seconds. Depths are in metres, winds in metres per second.</p>

    <h2>Three regimes</h2>
    <p>Each preset is a function that returns a configured model and its initial state, so an experiment names its regime in one line. The statistics below were measured on 200-state records with the default settings.</p>
    <table><thead><tr><th>Preset</th><th>What it is</th><th>Eddy std of <i>h</i></th><th>|U|max</th><th>Regime</th></tr></thead><tbody>{srows}</tbody></table>
    <p class="fig"><picture><source srcset="../../assets/img/figures/swesphere-regimes.webp" type="image/webp"><img class="fit" src="../../assets/img/figures/swesphere-regimes.jpg" alt="The three regimes of swesphere on the sphere"></picture></p>
    <p style="font-family:var(--display);font-size:13px;color:var(--muted);text-align:left">The three presets, same fields as above. Note the scales: the meridional wind and the depth anomaly of <code>waves</code> are an order of magnitude weaker than those of the forced presets.</p>

    <h2>Verified, and its limits measured</h2>
    <p>On the steady zonal flow of Williamson et al.\u2019s test case 2 the normalized <i>l</i><sub>2</sub> error of the depth after five days is 2.2&times;10<sup>-4</sup> at the default truncation and 5.5&times;10<sup>-5</sup> at twice the resolution: second order, as expected from the centred meridional differences. The Galewsky barotropic instability reproduces the published reference solution, with the global mass conserved to 10<sup>-6</sup> and the total energy to 10<sup>-4</sup> over ten days.</p>
    <p>Two limits of the model are worth knowing. The polar sponge, not the discretization, dominates the error of the default configuration on tests whose flow extends to the poles. And because the filter acts every few steps rather than every few seconds, the eddy amplitude of a regime is set by the interval between filter applications, not by the time step: runs that share an interval and differ by a factor of six in the time step agree within the natural variability of the flow.</p>

    <h2>Paper and how to cite</h2>
    <p>The software paper is under review at <i>SoftwareX</i>. Until it appears, please cite the package through its <code>CITATION.cff</code> (GitHub shows it under "Cite this repository"); this page will carry the DOI as soon as it is assigned.</p>
    <div class="cite"><p style="margin:0">Nino-Ruiz, E. D. (2026). swesphere: Shallow-water equations on the rotating sphere, a verified model with documented, reproducible flow regimes (Version 0.3.0) [Software]. <a href="https://github.com/enino84/swesphere">github.com/enino84/swesphere</a> · <a href="https://pypi.org/project/swesphere/">pypi.org/project/swesphere</a></p></div>

    <h2>Reproducing the experiments</h2>
    <p>Each experiment is a Docker Compose service that writes its results as CSV after every case; the figures are regenerated from those files.</p>
    <pre><code>docker compose build test
docker compose run --rm test
docker compose run -d verification   # independent of each other
docker compose run -d stability
docker compose run -d regimes
docker compose run -d footprint      # after regimes
docker compose run --rm figures      # after all</code></pre>

  </div>
  <div style="max-width:76ch;margin:44px auto 0">{facts([('Package','swesphere'),('Type','Model &middot; Python &middot; NumPy, SciPy, pyshtools'),('State','26,136 variables (66 &times; 132, three fields)'),('Cost','about 2 s per model day, one core'),('Regimes','waves, one_jet, two_jets'),('Paper','SoftwareX, submitted (2026)'),('Author','Elias D. Nino-Ruiz'),('Code','github.com/enino84/swesphere'),('Install','pip install swesphere'),('License','MIT')])}</div>
  <p style="max-width:76ch;margin:28px auto 0"><a class="btn dark" href="https://github.com/enino84/swesphere">GitHub</a> &nbsp; <a class="btn primary" href="https://pypi.org/project/swesphere/">PyPI</a></p>
  <div class="prose" style="max-width:76ch;margin:0 auto;display:none">
  </div>
</div></section>

"""
write('software/swesphere/index.html', shell('swesphere &middot; AML-CS', swesphere, 'Software', depth=2))


# ---------------------------------------------------------------- PEOPLE
def person(img, name, role, link=''):
    im = f'<img src="../assets/img/people/{img}" alt="{name}">' if img else '<i></i>'
    l = f' · <a href="{link}">Website</a>' if link else ''
    return f'<div class="person">{im}<h3>{name}</h3><p>{role}{l}</p></div>'
people = pagehead('People', 'The director, current students and everyone who has been part of the lab since 2017.', 'People') + f'''
<section class="dark" style="padding:64px 0"><div class="wrap">
  <div class="director" style="border:0;margin:0;padding:0">
    <img src="../assets/img/people/elias-nino.jpg" alt="Elias D. Nino-Ruiz">
    <div>
      <h3>Elias D. Nino-Ruiz, Ph.D.</h3>
      <div class="role">Director · Professor, Department of Computer Science and Engineering, Universidad del Norte</div>
      <p>Founded the lab in April 2017. Works on ensemble-based data assimilation, covariance matrix estimation and numerical optimization for atmospheric models.</p>
      <div class="profiles"><a href="https://enino84.github.io/">Personal site</a><a href="https://orcid.org/0000-0001-7784-8163">ORCID</a><a href="https://scholar.google.com/citations?user=IE8dAAgAAAAJ&hl=en">Google Scholar</a><a href="mailto:enino@uninorte.edu.co">Email</a></div>
    </div>
  </div>
</div></section>
<section><div class="wrap">
  <div class="sec-head"><h2>Current students</h2><p>Students working with the group.</p></div>
  <div class="grid-people">
    {person('hernaldo-penaranda.jpg','Hernaldo R. Peñaranda Bello','Ph.D. student · Atmospheric data downscaling via data assimilation and machine learning · Co-investigator, Banco de la República FPIT project')}
  </div>
</div></section>
<section class="tint"><div class="wrap">
  <div class="sec-head"><h2>Alumni</h2><p>Former students of the lab and the work they did with us.</p></div>
  <div class="grid-people">
    {person('andres-movilla.jpg','Andres Felipe Movilla Obregon','M.Sc. in Computer Science','https://andremov.github.io')}
    {person('giuliano.jpg','Giuliano','M.Sc. in Computer Science')}
    {person('alejandro-manotas.jpg','Alejandro Manotas','M.Sc. in Computer Science')}
    {person('omar-mejia.jpg','Omar Angel Mejia Suarez','M.Sc. in Computer Science · Data assimilation for air-quality estimation','https://sites.google.com/view/omarmejiasuarez/inicio')}
    {person('sebastian-ariza.jpg','Sebastian Ariza','M.Sc. in Computer Science')}
    {person('juan-calabria.jpg','Juan C. Calabria Sarmiento','Ph.D. in Computer Science · 4D-Var for wind energy estimation')}
    {person('luis-guzman.jpg','Luis G. Guzman Reyes','Ph.D. in Computer Science · Shrinkage covariance estimation in EnKF')}
    {person('rolando-beltran.jpg','Rolando Beltran Arrieta','Ph.D. in Computer Science · Adjoint-free 4D-Var')}
    {person('alfonso-mancilla.jpg','Alfonso Mancilla Herrera','Ph.D. in Computer Science · Non-Gaussian data assimilation')}
    {person('randy-consuegra.jpg','Randy Consuegra Ortega','M.Sc. in Computer Science · AMLCS-DA package')}
    {person('felipe-acevedo.jpg','Felipe Acevedo García','M.Sc. in Computer Science · Data-driven weather forecast')}
    {person('luis-morales.jpg','Luis E. Morales Retat','M.Sc. in Computer Science · Adaptive localization via Tabu Search')}
    {person('juan-rodriguez.jpg','Juan Rodriguez','M.Sc. in Computer Science')}
  </div>
</div></section>'''
write('people/index.html', shell('People: AML-CS', people, 'People', depth=1))

# ---------------------------------------------------------------- TALKS & EVENTS
series = [
 ('31-07-2020','31 Jul 2020','Spanish','Algunos aspectos teóricos y prácticos de la asimilación de datos en la predicción meteorológica','Juan Carlos De Los Reyes, Ph.D. · MODEMAT, Ecuador','https://youtu.be/05F8pX-IIIA'),
 ('14-08-2020','14 Aug 2020','English','Scientific Machine Learning and its potentials','Haiyan Cheng, Ph.D. · Willamette University, USA',''),
 ('28-08-2020','28 Aug 2020','English','Nature-inspired algorithms: challenges and open problems','Xin-She Yang, Ph.D. · National Physical Laboratory / Middlesex University, UK','https://drive.google.com/file/d/1QXyE74a6RNGI6DvfOby0ORhRuLgzB7tl/view?usp=sharing'),
 ('11-09-2020','11 Sep 2020','English','Calibration and Kalman filtering for tide and storm-surge models','Martin Verlaan, Ph.D. · Deltares, The Netherlands','https://youtu.be/K3Yt4zkXyUk'),
 ('12-11-2020','12 Nov 2020','Spanish','Towards scalable algorithms for distributed optimization and learning','César A. Uribe, Ph.D. · Massachusetts Institute of Technology, USA','https://youtu.be/zw-S7B2h3cM'),
 ('24-11-2020','24 Nov 2020','English','Data assimilation: from dynamically based to data-driven approaches','Alberto Carrassi, Ph.D. · University of Reading, UK / Utrecht University','https://youtu.be/6rDwD6CqPBM'),
 ('18-03-2021','18 Mar 2021','Spanish','Model error covariance estimation in particle filters using batch and online smoother-free adaptations of the EM algorithm','María Magdalena Lucini, Ph.D. · FaCENA, UNNE / CONICET, Argentina','https://drive.google.com/file/d/140gKi8jwk1bONUfC7kczxscHJRap59xT/view?usp=sharing'),
]
vids = ''.join(f'<div class="video">{f"<a href=\"{u}\">" if u else ""}<img src="../assets/img/talks/{img}.jpg" alt="{t}">{"</a>" if u else ""}<h3>{f"<a href=\"{u}\">{t}</a>" if u else t}</h3><p>{d} · {lang}{" · Recording" if u else ""}<br>{v}</p></div>' for img,d,lang,t,v,u in series)
keynotes = [
 ('9 Jun 2021','Ensemble based Data Assimilation via a Modified Cholesky Decomposition','EnKF Workshop 2021 · NORCE, Norway · English','http://www.youtube.com/watch?v=7_laGIOn__I&t=238m39s','Keynote'),
 ('22 Jan 2019','Ensemble Kalman Filter Based on a Modified Cholesky Decomposition','ISDA 2019, RIKEN R-CCS, Kobe, Japan · English','https://www.youtube.com/watch?v=1eqTuMCGnKY','Keynote'),
 ('24 Jun 2021','Implementaciones eficientes de métodos de asimilación de datos secuenciales para el pronóstico meteorológico','AUGM webinar · Spanish','https://www.youtube.com/watch?v=F-fp1Ze5a7g','Invited'),
 ('27 May 2020','Uso de la analítica de datos para enfrentar los nuevos y rápidos retos de nuestra sociedad','Universidad del Norte webinar · Spanish','https://www.youtube.com/watch?v=COo-wWCS46o','Invited'),
 ('15 May 2020','Métodos de machine learning e inteligencia artificial: oportunidades para estimar el impacto del SARS-CoV-2 en Colombia','Universidad del Norte webinar · Spanish','https://www.youtube.com/watch?v=mW3P-UxZDZA','Invited'),
 ('19 Sep 2019','Efficient Implementation of Ensemble Based Methods','1st International Workshop on Data Assimilation for Decision Making, Barranquilla · English','https://youtu.be/cf80zobQzGM','Invited'),
 ('27 Nov 2018','Covariance Matrix Estimation','Ph.D. in Mathematical Engineering seminar, Universidad EAFIT · English','https://youtu.be/LELXfvfQTXE','Invited'),
]
kh = ''.join(f'<div class="talk"><time>{d}</time><div><a href="{u}">{t}</a><small>{v} · {k}</small></div></div>' for d,t,v,u,k in keynotes)
program = [('08:00','Welcome and programme presentation',''),('08:10','Data Assimilation Context','Elias D. Niño Ruiz, Universidad del Norte'),('08:30','Localized Stochastic Shrinkage Rejuvenation in the Ensemble Transport Particle Filter','Andrey Popov, Virginia Tech, USA'),('09:10','Data-Driven Methods for Weather Forecast','Felipe Acevedo, Universidad del Norte'),('09:30','On the robustness of Ensemble Based Data Assimilation','Santiago Lopez, Universidad EAFIT'),('10:00','Assimilating infrasound measurements to constrain stratospheric variables','Javier Amezcua, University of Reading, UK'),('10:40','Data Assimilation using the EnKF with a Modified Cholesky decomposition','Randy Consuegra, Universidad del Norte'),('11:00','Ensemble Kalman Smoother via Modified Cholesky Decomposition','Andres Yarce Botero, TU Delft'),('11:20','Variance localization schemes via precision matrix in numerical weather forecast','Valentina Movil Sandoval, Universidad EAFIT'),('11:40','Airborne atmospheric measurement and data assimilation platform','Simple-Space EAFIT')]
ph = ''.join(f'<div class="talk"><time>{t} COT</time><div>{x}<small>{s}</small></div></div>' for t,x,s in program)
talks = pagehead('Talks &amp; events', 'Recorded talks by the lab and its guests, workshops we organise, and calls for papers.', 'Talks &amp; events') + f'''
<section><div class="wrap">
  <div class="sec-head"><h2>Talk series in Computer Science and Applications</h2><p>An online series of invited talks hosted by the lab in 2020–2021. Recordings where available.</p></div>
  <div class="videos">{vids}</div>
</div></section>
<section class="tint"><div class="wrap two">
  <div><div class="sec-head" style="grid-template-columns:1fr;gap:10px"><h2>Keynote and invited talks</h2><p>By Elias D. Nino-Ruiz.</p></div>{kh}</div>
  <div>
    <div class="sec-head" style="grid-template-columns:1fr;gap:10px"><h2>Calls &amp; awards</h2><p></p></div>
    <div class="event"><span class="tag">Call for papers</span><h3>IJAI special issue on machine learning methods to solve inverse problems</h3><p>International Journal of Artificial Intelligence. Topics: data assimilation, inverse problems, uncertainty quantification, data-driven models. Guest editor: Elias D. Nino-Ruiz. <a href="http://www.ceser.in/ceserp/index.php/ijai/about/editorialPolicies#custom-1">Special issue website</a>.</p></div>
    <div class="event"><span class="tag">Award</span><h3>Best Workshop Paper Award, ICCS 2017</h3><p>A Surrogate Model Based on Mixtures of Taylor Expansions for Trust Region Based Methods. Zurich, June 2017.</p></div>
  </div>
</div></section>
<section id="workshop"><div class="wrap">
  <div class="sec-head"><h2>3rd International Workshop on Data Assimilation</h2><p>Organised by Universidad del Norte, AML-CS and Universidad EAFIT as part of the Minciencias-funded ExPoR2 programme (SIGP 68747).</p></div>
  <div class="two">
    <div class="prose">
      <p>Data assimilation adjusts an imperfect numerical forecast according to real, noisy observations. The workshop addressed open issues in the community: efficient implementations of background error covariance estimators, matrix-free ensemble Kalman filters for highly non-linear models, adjoint-free 4D-Var methods, and sampling methods for non-Gaussian data assimilation.</p>
      <p style="margin-top:20px"><img src="../assets/img/sponsors/uninorte-logo.jpg" alt="Universidad del Norte" style="height:56px;margin-right:24px;vertical-align:middle"><img src="../assets/img/sponsors/eafit-logo.jpg" alt="Universidad EAFIT" style="height:56px;vertical-align:middle"></p>
    </div>
    <div>{ph}</div>
  </div>
</div></section>'''
write('talks/index.html', shell('Talks & events: AML-CS', talks, 'Talks & events', depth=1))

# ---------------------------------------------------------------- RESOURCES (guides from markdown)
GUIDES = [
 ('wrf-wrfda-unhpc','posts/wrf-wrfda-syseng-unhpc/index.md','Run WRF and WRFDA on UN-HPC','Install, configure and run the Weather Research and Forecasting model and WRFDA on CentOS 7 / OpenHPC.','June 2021'),
 ('mpi4py-unhpc','posts/run-mpi4py-unhpc/index.md','Set up mpi4py on UN-HPC','mpi4py with miniconda, with examples for interactive sessions and SBATCH jobs.','April 2021'),
 ('python-conda-unhpc','posts/run-python-scripts-unhpc/index.md','Run Python scripts with conda on UN-HPC','Virtual environments on the cluster, plus JupyterLab through an SSH tunnel.','June 2021'),
 ('netcdf-c-fortran','posts/install-c-and-fortran-netcdf/index.md','Install C and Fortran NetCDF libraries','Step-by-step PDF for Ubuntu.','February 2017'),
]
def md_body(path):
    txt = open(os.path.join(SRC, path)).read()
    txt = re.sub(r'^---.*?---\s*', '', txt, flags=re.S).replace('<!--more-->', '')
    return markdown.markdown(txt, extensions=['fenced_code', 'tables'])
cards = ''.join(f'<a class="guide" href="{slug}/"><h3>{t}</h3><p>{d}</p><span>{when}</span></a>' for slug,_,t,d,when in GUIDES)
res = pagehead('Resources', 'Guides for the Universidad del Norte HPC cluster, the Barranquilla forecast viewer and the software the lab maintains.', 'Resources') + f'''
<section><div class="wrap">
  <div class="sec-head"><h2>HPC guides</h2><p>Written for UN-HPC (CentOS 7 / OpenHPC), but most steps apply to any Slurm cluster.</p></div>
  <div class="guides">{cards}</div>
</div></section>
<section class="tint"><div class="wrap">
  <div class="sec-head"><h2>Tools &amp; software</h2><p>Open-source code and operational systems maintained by the group.</p></div>
  <div class="guides">
    <a class="guide" href="../wrf-baq-0.5km/"><h3>WRF-BAQ 0.5 km forecast viewer</h3><p>Barranquilla forecasts at 0.5 km grid spacing, updated every 3 hours on the Granado HPC cluster.</p><span>Operational</span></a>
    <a class="guide" href="../software/"><h3>Software packages</h3><p>TEDA, PyTEDA-web, QG-Python, swesphere, AMLCS-DA and the modified Cholesky precision package, all open source and documented in peer-reviewed papers.</p><span>Software page</span></a>
  </div>
</div></section>'''
write('resources/index.html', shell('Resources: AML-CS', res, 'Resources', depth=1))
for slug, path, t, d, when in GUIDES:
    body = pagehead(t, d, f'<a href="../">Resources</a> / Guide') + f'<section><div class="wrap"><article class="prose">{md_body(path)}</article></div></section>'
    body = body.replace('<div class="crumb"><a href="../">Home</a>', '<div class="crumb"><a href="../../">Home</a>')
    write(f'resources/{slug}/index.html', shell(f'{t}: AML-CS', body, 'Resources', depth=2))

# ---------------------------------------------------------------- WRF-BAQ
wrf = open(os.path.join(SRC, 'wrf-baq-0.5km/index.md')).read()
wrf = re.sub(r'^---.*?---\s*', '', wrf, flags=re.S)
wrf_html = markdown.markdown(wrf, extensions=['fenced_code', 'tables'])
wrf_body = pagehead('WRF-BAQ 0.5 km forecast', 'Barranquilla forecasts at 0.5 km grid spacing, updated every 3 hours on the Granado HPC cluster at Universidad del Norte.', 'WRF-BAQ 0.5 km') + f'<section><div class="wrap"><article class="prose" style="max-width:none">{wrf_html}</article></div></section>'
write('wrf-baq-0.5km/index.html', shell('WRF-BAQ 0.5 km forecast: AML-CS', wrf_body, 'Resources', depth=1,
  extra_head='<link rel="stylesheet" href="../assets/css/wrf-baq.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.css"><script src="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js"></script><script src="../assets/js/wrf-baq.js"></script><script>document.addEventListener("DOMContentLoaded",()=>{if(window.initWRFBaqApp)window.initWRFBaqApp()});</script>'))

open(os.path.join(OUT, '.nojekyll'), 'w').write('')
open(os.path.join(OUT, 'README.md'), 'w').write('''# AML-CS website

Sitio estático del Applied Math and Computer Science Lab (Universidad del Norte).
No necesita Hugo ni Jekyll: es HTML, CSS y JS puros, listo para GitHub Pages.

## Cómo publicar

1. Borra el contenido anterior del repo `AML-CS.github.io` (o crea una rama nueva).
2. Copia **todo** lo que hay en esta carpeta en la raíz del repo.
3. `git add -A && git commit -m "Nuevo diseño" && git push`
4. En Settings → Pages asegúrate de que la fuente sea la rama `master`/`main`, carpeta `/ (root)`.

## Estructura

- `index.html`: portada
- `projects/`: proyectos y financiadores (Banco de la República, Minciencias)
- `publications/`: lista completa con filtros
- `people/`, `talks/`, `resources/`, `wrf-baq-0.5km/`
- `assets/css/site.css`: todo el diseño
- `assets/js/site.js`: menú móvil, animación del hero, filtros de publicaciones
- `assets/img/`: logo, fotos y figuras

## Cómo editar

- **Publicaciones y contenido**: el sitio se genera con `build.py` (incluido). Edita la lista `PUBS`
  o los textos en ese archivo y ejecuta `python3 build.py` para regenerar todas las páginas.
  También puedes editar los `.html` directamente si es un cambio pequeño.
- **Logos de patrocinadores**: en `assets/img/sponsors/`.
- **Fotos de estudiantes**: `assets/img/people/`, cuadradas (480×480).
''')
print('built')
