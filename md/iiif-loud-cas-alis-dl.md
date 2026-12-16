---
marp: true
lang: fr
author: Julien A. Raemy
title: "Des données liées aux données utilisables : IIIF, Linked Art et l'approche LOUD"
description: "Présentation de Julien A. Raemy donnée le 22 janvier 2027 dans le cadre du cours « Interopérabilité sémantique du patrimoine culturel : données liées, identifiants, vocabulaires et IIIF » du CAS ALIS-DL (Universités de Berne et Lausanne). Introduction à l'International Image Interoperability Framework (IIIF), à Linked Art et aux principes Linked Open Usable Data (LOUD)."
keywords: IIIF, Linked Art, LOUD, Linked Open Usable Data, Données liées, Interopérabilité sémantique, Patrimoine culturel, Web Annotation, Copyfraud
image: https://julsraemy.ch/prezi/assets/og/iiif-loud-cas-alis-dl.jpg
url: https://julsraemy.ch/prezi/iiif-loud-cas-alis-dl.html
presented: 2027-01-22
event: "CAS ALIS-DL, Interopérabilité sémantique du patrimoine culturel : données liées, identifiants, vocabulaires et IIIF"
place: 'Bern, Switzerland'
theme: beam
paginate: true
_paginate: false

---

![bg opacity:.15](https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/pct:0,0,93,100/2000,/0/default.jpg)

<div style="text-align: center; font-size: 150%">

## Des données liées aux données utilisables

</div>

<div style="text-align: center; font-size: 125%">

### IIIF, Linked Art et l'approche LOUD

</div>

<div style="text-align: center; font-size: 84%">

**Dr. Julien A. Raemy**
docuteam, Université de Berne
[![ORCID](https://img.shields.io/static/v1?label=ORCID&message=0000-0002-4711-5759&color=A6CE39&logo=orcid)](https://orcid.org/0000-0002-4711-5759) [![Google Scholar](https://img.shields.io/static/v1?label=Google%20Scholar&message=Julien%20A.%20Raemy&color=4285F4&logo=googlescholar)](https://scholar.google.ch/citations?user=pGROUG0AAAAJ&hl) [![GitHub](https://img.shields.io/static/v1?label=GitHub&message=julsraemy&color=181717&logo=github)](https://github.com/julsraemy) [![Mastodon](https://img.shields.io/static/v1?label=Mastodon&message=@julsraemy@hcommons.social&color=6364FF&logo=mastodon)](https://hcommons.social/@julsraemy)

_Interopérabilité sémantique du patrimoine culturel : données liées, identifiants, vocabulaires et IIIF_ | Bloc 2
22.01.2027 | CAS ALIS-DL, Universités de Berne et Lausanne

</div>

<!-- 

Bonjour à toutes et à tous. Après le bloc de Baptiste sur les enjeux et principes de l'interopérabilité sémantique, on passe de la théorie à deux standards communautaires très concrets : IIIF et Linked Art. Le fil conducteur : comment des données « liées » deviennent réellement « utilisables ».

En fond : la carte des courses postales suisses de 1851 (Archives PTT), un réseau de nœuds et de liens avant l'heure. Elle est recadrée à la volée par l'API IIIF Image (pct:0,0,93,100, pour masquer la mire de couleurs) : vous la manipulerez vous-mêmes cet après-midi.

-->

---

<!-- header: Julien A. Raemy | Des données liées aux données utilisables | [![w:35 CC BY 4.0](https://julsraemy.ch/prezi/assets/cc-by.svg)](https://creativecommons.org/licenses/by/4.0/) -->
<!-- footer: CAS ALIS-DL | Bloc 2 | 22.01.2027
 -->

# Déroulement

<div style="font-size: 90%;">

1. **Du lien à l'usage** : pourquoi « liées » ne suffit pas
2. **Pourquoi IIIF ?** : les images au cœur du patrimoine
3. **Comment ça marche** : API Image et API Presentation
4. **LOUD** : cinq principes pour des données utilisables
5. **Linked Art** : décrire le patrimoine, relier les images
6. **Droits et limites** : copyfraud, robots et gouvernance
7. **Synthèse et suite** : vers les exercices

</div>

<div style="font-size: 70%;">

Fil rouge : _Sous les étoiles : poésies_ d'**Isabelle Kaiser** (1866-1925), Genève, 1890, sur [e-rara](https://doi.org/10.3931/e-rara-139152)

</div>

<!-- 

Timing indicatif (90 min) : 1) 5 min, 2) 15 min, 3) 20 min, 4) 15 min, 5) 15 min, 6) 12 min, 7) 8 min. En cas de retard, condenser la partie LOUD.

Chaque partie se termine par un renvoi vers un exercice de l'après-midi : on prépare le terrain, on ne fait pas les exercices.

-->

---

 ![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## 1. Du lien à l'usage

---

# Ce que nous a appris le bloc 1

- Des **identifiants** stables (Cool URIs, PID) pour désigner les choses
- Des **vocabulaires contrôlés** et des **autorités** (GND, Wikidata, Getty) pour s'accorder sur leur sens
- Des **données liées** (RDF) pour relier les descriptions entre institutions

## Mais...

- Les approches LOD classiques n'offrent pas de solution standardisée pour les **objets numérisés** et nativement numériques
- La complexité de **SPARQL** et des ontologies crée des barrières pour les utilisateur·rice·s et les développeur·euse·s

> "IIIF is conceptually Linked Open Data. [It] is a visual support for LOD" [Cossu 2020]

<!-- 

Diapo de transition avec le bloc de Baptiste : ne pas refaire RDF ni les 5 étoiles. On rappelle les acquis, puis on pose le problème : les données liées sont puissantes mais souvent peu utilisées, et elles négligent la dimension visuelle du patrimoine. 

Question à la salle (à main levée) : qui a déjà écrit une requête SPARQL ? Qui a déjà zoomé dans un manuscrit numérisé en ligne ? Les deux reposent sur des données structurées, mais l'une est bien plus « utilisable » que l'autre.

-->

---

 ![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## 2. Pourquoi IIIF ?

---

![bg opacity:.3](https://media.getty.edu/iiif/image/0dd0592d-5542-4590-a9f5-571864e1c68c/full/1000,/0/default.jpg)
![bg opacity:.3](https://books-as-data.ch/media/iiif/3/gbooks/ubbs-00120093_00000398.jp2/full/1000,/0/default.jpg)
![bg opacity:.3](https://iiif.hedera.unige.ch/iiif/2/bodmerlab/1072205288/1072205288_015.jpg/full/1000,/0/default.jpg)
![bg opacity:.3](https://iiif.io/api/image/3.0/example/reference/4ce82cef49fb16798f4c2440307c3d6f-newspaper-p1/full/1000,/0/default.jpg)

## <!-- fit --> Les images sont des vecteurs d'information fondamentaux

<!-- 

Quatre images, quatre institutions, toutes servies en IIIF :
- Vincent van Gogh, Portrait de Joseph Roulin, J. Paul Getty Museum : https://www.getty.edu/art/collection/object/103QZR
- Basel, Universitätsbibliothek, UBH Rb 1982, via Books as Data : https://n2t.net/ark:24630/gbp1119495675p0.de
- PB 3 Papyri, Fondation Martin Bodmer, via BodmerLab (UNIGE) : https://bodmerlab.unige.ch/fr/constellations/papyri/barcode/1072205288
- Berliner Tageblatt - 1925-02-16, via Europeana :  https://www.europeana.eu/portal/record/9200355/BibliographicResource_3000096302605.html

-->

---

# Le problème : un monde de silos et de doublons

<div style="display: flex; gap: 40px; align-items: center;">
<div style="flex: 1; font-size: 85%;">

<img src="https://julsraemy.ch/prezi/assets/silos.png" alt="Silos" style="width: 300px; height: 178px; object-fit: cover;">

La diffusion d'images sur le web a longtemps été **difficile, lente, coûteuse et cloisonnée**.

**Chaque institution, sa technologie** : les images sont copiées, recadrées, redimensionnées, et le lien vers la source se perd.

</div>
<div style="flex: 1.25; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/silos-repos.png" alt="Trois dépôts en silos, sans interopérabilité" style="width: 100%;">
</div>
</div>

<!-- 

Chaque institution a longtemps développé sa propre visionneuse, son propre format, ses propres dérivés d'images. Résultat : impossible de comparer deux manuscrits conservés dans deux bibliothèques sans télécharger les images, et les mêmes efforts sont dupliqués partout.

-->

---

# La solution : IIIF

<div style="display: flex; gap: 22px; align-items: center;">
<div style="flex: 1.15;">

**International Image Interoperability Framework**
https://iiif.io | _prononcé « triple-eye-eff »_

- **Un modèle** pour présenter et annoter des objets numériques.

- **Une communauté mondiale** qui développe des API partagées, les implémente dans des logiciels et expose des contenus interopérables sur le web.

<div style="font-size: 65%;">

Né en 2011 d'une initiative d'institutions académiques et patrimoniales, dont Oxford, Stanford et la British Library [Snydman et al. 2015]. 

</div>

</div>
<div style="flex: 1; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/IIIF-logo-500w.png" alt="Logo IIIF" style="width: 100px; height: 100px; display: block; margin: 0 auto 14px;">
<img src="https://iiif.io/assets/images/heroes/event_2.webp" alt="Participant·e·s de la conférence annuelle IIIF à Göttingen (2019)" style="max-width: 100%; max-height: 360px; border-radius: 12px;">
<div style="font-size: 65%;">

Conférence annuelle IIIF à Göttingen (2019)

</div>
</div>
</div>

<!-- 

IIIF est une suite de standards ouverts et gratuits, pas un produit : n'importe qui peut les implémenter. Un consortium soutient la communauté (bibliothèques, archives, musées, universités, entreprises).

-->

---

# Zoom profond

![center w:800](https://julsraemy.ch/prezi/assets/iiif_deepzoom.gif)

<div style="font-size: 50%;">

近江國絵圖 (Ōmi Kuni-ezu). 1837. 1 carte en couleur, 345 × 504 cm, échelle 1:21 600. Stanford University Libraries. https://purl.stanford.edu/hs631zg4177
Manifest IIIF : https://purl.stanford.edu/hs631zg4177/iiif/manifest

</div>

<!-- 

Carte de la province d'Ōmi (actuelle préfecture de Shiga), 1837 : plus de 3 mètres sur 5 dans la réalité. Le zoom profond permet de lire chaque détail sans manipuler l'original ni télécharger un fichier énorme : la visionneuse ne charge que les tuiles visibles.

-->

---

# Comparer des ressources

![center](https://julsraemy.ch/prezi/assets/compare.gif)

<div style="font-size: 50%;">

Lettre des Alexander Hamilton Papers (6 septembre 1780), Library of Congress

</div>

<!-- 

Ce que vous ferez cet après-midi dans Mirador avec les ressources trouvées autour d'Isabelle Kaiser (exercice a).

-->

---

# Réunifier des fonds dispersés

![center w:600](https://julsraemy.ch/prezi/assets/biblissima-demo.gif)

<div style="font-size: 50%;">

Démo de reconstitution virtuelle du manuscrit 5 de Châteauroux. https://demos.biblissima.fr/chateauroux/demo/
Manifest IIIF : https://iiif.biblissima.fr/chateauroux/B360446201_MS0005/manifest.json

</div>

---

# Rechercher dans le texte

![center](https://julsraemy.ch/prezi/assets/content-search.gif)

<div style="font-size: 50%;">

Franks, Kendal; Royal College of Surgeons of England. 1883. _The Germ Theory_. Wellcome Library. https://wellcomecollection.org/works/fcvqahh3
Manifest IIIF : https://iiif.wellcomecollection.org/presentation/v2/b22458876

</div>

---

# Faire participer le public

![center w:640](https://julsraemy.ch/prezi/assets/crowdsourcing-nlw.gif)

<div style="font-size: 50%;">

Projet Torf de la Bibliothèque nationale du pays de Galles, réalisé avec la plateforme Madoc de Digirati

</div>

<!-- 

Crowdsourcing : le public identifie des personnes, des lieux ou des objets sur des documents numérisés. Les contributions sont des annotations IIIF, qui peuvent aussi être géolocalisées.

-->

---

# Raconter une image

![center w:600](https://julsraemy.ch/prezi/assets/storiiies.gif)

<div style="font-size: 50%;">

Storiiies, Cogapp : https://www.cogapp.com/r-d/storiiies

</div>

<!-- 

Storytelling : guider le public à travers une image par une suite d'annotations, comme une visite commentée. Un outil de médiation simple, construit sur les annotations IIIF.

-->

---

# Superposer des techniques d'imagerie

![center w:680](https://julsraemy.ch/prezi/assets/Leiden_curtain_viewer.gif)

<div style="font-size: 50%;">

The Leiden Collection, Curtain Viewer : https://www.theleidencollection.com/viewer/david-and-uriah/
Manifest IIIF : https://www.theleidencollection.com/iiif/presentation/v2/2568/manifest/

</div>

<!-- 

Comparer différentes couches d'imagerie d'une même œuvre (lumière visible, infrarouge, rayons X) : intéressant pour la restauration et l'étude matérielle.

-->

---

# Au-delà des images : l'histoire orale

![center w:700](https://julsraemy.ch/prezi/assets/iiif-docuteam-2026/utk-iiif-av.gif)

<div style="font-size: 50%;">

Entretien avec Adesola Odunayo, 23 avril 2020. _Rising from the Ashes_, University of Tennessee : https://digital.lib.utk.edu/concern/videos/c4ef3916-8960-4f34-a56c-628605cb4c7a
Manifest IIIF : https://digital.lib.utk.edu/concern/videos/c4ef3916-8960-4f34-a56c-628605cb4c7a/manifest

</div>

<!-- 

IIIF décrit aussi l'audio et la vidéo (depuis la version 3.0 de l'API Presentation) : ici, un entretien vidéo d'histoire orale présenté avec sa transcription synchronisée. Pertinent pour les archives audiovisuelles.

-->

---

# Au-delà des images : la musique

![center w:700](https://iiif.io/assets/uploads/ddmal_section.gif)

<div style="font-size: 50%;">

Démo IIIF AV Player de l'Université McGill
Manifest IIIF : https://ddmal.ca/IIIF-AV-player/samples/Chopin_Etude_Op_10_No_9_vid/manifest_chopin_etude_vid_multicanvas.json

</div>

<!-- 

Une interprétation filmée d'une étude de Chopin, synchronisée avec sa partition : vidéo et images numérisées réunies dans un même Manifest.

-->

---

# Explorer une archive photographique

![center w:780](https://julsraemy.ch/prezi/assets/12sunsets.gif)

<div style="font-size: 50%;">

12 Sunsets, les photographies de Sunset Boulevard par Ed Ruscha (Getty Research Institute) : https://12sunsets.getty.edu/

</div>

<!-- 

Plateforme interactive lancée en 2020 par le J. Paul Getty Trust pour explorer Sunset Boulevard sur près de 60 ans (1965-2007), tel que photographié par Ed Ruscha. Les quelque 65 000 photographies sont servies en IIIF et reliées au Getty Research Institute : IIIF comme intermédiaire entre l'archive et une expérience de médiation sur mesure.

-->

---

# IIIF dans le monde

<div style="display: flex; gap: 28px; align-items: flex-start;">
<div style="flex: 1.6; text-align: center;">
<iframe src="https://julsraemy.ch/prezi/assets/iiif-map.html" title="Carte des institutions utilisant IIIF" style="width: 100%; height: 430px; border: 0;" loading="lazy" allowfullscreen></iframe>
<div style="font-size: 60%;">

Carte inspirée de la carte communautaire des institutions utilisant IIIF : https://bit.ly/iiifmap

</div>
</div>
<div style="flex: 1; font-size: 62%;">

**Bibliothèques**
BnF, British Library, Library of Congress, Vaticane, bibliothèques nationales du pays de Galles et d'Écosse

**Archives**
Archives fédérales suisses, Archives nationales de Suède, Internet Archive

**Musées**
Rijksmuseum, Victoria & Albert Museum, National Gallery of Art, Getty, Yale Center for British Art

**Universités et agrégateurs**
Cambridge, Harvard, Oxford, Stanford, Europeana, DPLA

**Un consortium** de 73 membres (2026) finance et coordonne la communauté : https://iiif.io/community/consortium/

</div>
</div>

<!-- 

Une communauté mondiale et ouverte. Et ce ne sont que les institutions connues : comme IIIF est ouvert, chacun peut l'implémenter sans le déclarer.

Le consortium IIIF (73 membres en 2026 : 3 membres « Champion », 44 membres à part entière et 26 membres associés, en rouge et bleu sur la carte ; liste : https://iiif.io/community/consortium/members/) finance et coordonne la communauté : groupes de travail, rédaction des spécifications, événements. Mais n'importe qui peut participer aux groupes et aux appels communautaires sans en être membre.

-->

---

# IIIF en Suisse

<div style="display: flex; gap: 24px; font-size: 62%;">
<div style="flex: 1;">

### Bibliothèques

_plateformes mutualisées_
- [e-codices](https://www.e-codices.ch/)
- [e-manuscripta](https://www.e-manuscripta.ch/)
- [e-rara](https://www.e-rara.ch/)
- [e-periodica](https://www.e-periodica.ch/)
- [Fragmentarium](https://fragmentarium.ms/)
- [ZentralGut](https://zentralgut.ch/)
- [Books as Data](https://books-as-data.ch/)

_institutions_
- [Bibliothèque de Genève - Manuscrits et archives privées](https://archives.bge-geneve.ch)
- [Plume](https://plume.epfl.ch/) (EPFL)

</div>
<div style="flex: 1;">

### Archives

- [Archives fédérales suisses](https://www.recherche.bar.admin.ch/)
- [Archives de la Ville de Genève](https://archives.geneve.ch)
- [Archives PTT](https://www.pttarchiv.ch/)
- [Swiss Performing Arts Platform](https://www.performing-arts.ch/) (SAPA)

</div>
<div style="flex: 1;">

### Musées et fondations

- [Kunstmuseum Basel](https://iiif.kumu.swiss/)
- [Kunsthaus Zürich](https://digital.kunsthaus.ch/)
- [SKKG](https://digital.skkg.ch/) (Stiftung für Kunst, Kultur und Geschichte)
- [BodmerLab](https://bodmerlab.unige.ch/) (Fondation Bodmer et Université de Genève)

</div>
<div style="flex: 1;">

### Recherche et infrastructures

- [DaSCH](https://www.dasch.swiss)
- [PARC](https://www.parc-portal.org/) (Université de Bâle)
- [Hedera](https://hedera.unige.ch/) (Université de Genève)

</div>
</div>

<div style="font-size: 75%;">

Il s'agit d'une liste non exhaustive. Le rapport _IIIF in Switzerland_ donne un aperçu plus large [Raemy 2026a]. A noter que d'autres implémentations de IIIF existent en Suisse, mais ne sont pas (entièrement) compatibles avec les spécifications.

</div>


<!-- 

Question à la salle : votre institution sert-elle déjà ses images en IIIF ? Si oui, savez-vous où trouver le lien vers le Manifest ?

-->

---

# Notre fil rouge dans une visionneuse

<div style="width:100%; max-width:1000px; height:430px; margin:0 auto;">
  <iframe 
    src="https://julsraemy.ch/prezi/assets/clover.html?iiif-content=https://www.e-rara.ch/i3f/v20/30561631/manifest" 
    title="Clover IIIF : Sous les étoiles d'Isabelle Kaiser" 
    style="width:100%; height:100%; border:none;">
  </iframe>
</div>

<div style="font-size: 40%;">

Kaiser, Isabelle. _Sous les étoiles : poésies_. Genève : H. Georg, 1890. Zentralbibliothek Zürich, CFM K 955. https://doi.org/10.3931/e-rara-139152
Manifest IIIF : https://www.e-rara.ch/i3f/v20/30561631/manifest. Visionneuse : [Clover IIIF](https://clover.iiif.library.northwestern.edu/?iiif-content=https://www.e-rara.ch/i3f/v20/30561631/manifest) (Northwestern University)

</div>

<!-- 

Démo en direct : le même livre, servi par e-rara, mais affiché dans Clover, une visionneuse développée à Northwestern University (Chicago). e-rara n'a rien eu à faire pour que cela fonctionne : c'est tout l'intérêt de l'interopérabilité. Montrer la navigation, le zoom, la table des matières, les métadonnées.

-->

---

# Des visionneuses interchangeables

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; font-size: 55%; text-align: center;">
<div><img src="https://julsraemy.ch/prezi/assets/iiif-docuteam-2026/v_mirador.jpg" style="width:100%"><br><a href="https://projectmirador.org/">Mirador</a></div>
<div><img src="https://julsraemy.ch/prezi/assets/iiif-docuteam-2026/v_uv.jpg" style="width:100%"><br><a href="https://universalviewer.io/">Universal Viewer</a></div>
<div><img src="https://julsraemy.ch/prezi/assets/iiif-docuteam-2026/v_tify.jpg" style="width:100%"><br><a href="https://tify.rocks/">TIFY</a></div>
<div><img src="https://julsraemy.ch/prezi/assets/iiif-docuteam-2026/v_curation.jpg" style="width:100%"><br><a href="https://codh.rois.ac.jp/icp/index.html">IIIF Curation Platform</a></div>
<div><img src="https://julsraemy.ch/prezi/assets/iiif-docuteam-2026/v_glycerine.jpg" style="width:100%"><br><a href="https://glycerine.io/try-viewer/">Glycerine</a></div>
<div><img src="https://julsraemy.ch/prezi/assets/iiif-docuteam-2026/v_clover.jpg" style="width:100%"><br><a href="https://clover.iiif.library.northwestern.edu/">Clover</a></div>
</div>

<!-- 

Une même ressource, plusieurs visionneuses : l'institution n'est plus prisonnière d'un logiciel, et les utilisateur·rice·s choisissent l'outil adapté à leur usage. → Exercice a (detektIIIF et Mirador).

-->

---

![bg width:1100px](https://julsraemy.ch/prezi/assets/iiif-apis.gif)

<!-- 

Ce que permettent les API IIIF en une animation : des images et des objets conservés dans des institutions différentes, réunis, comparés et annotés dans un même espace, sans copier les fichiers. Transition vers la diapo suivante : l'écosystème qui rend cela possible.

-->

---

# Un écosystème

![center w:860](https://julsraemy.ch/prezi/assets/iiif-ecosystem.png)

<div style="font-size: 75%;">

**Une interface bien définie rend les briques interchangeables** : on peut changer de visionneuse, de serveur, ou des deux, et chercher ou annoter à travers plusieurs dépôts.

</div>

<!-- 

La normalisation par les API permet de chercher à travers plusieurs dépôts, de voir les annotations d'autres institutions, ou d'afficher les images d'une institution dans une application tierce. Transition vers la partie suivante : comment ça marche concrètement.

-->

---

 ![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## 3. Comment ça marche

---

# Les API IIIF

- **API Image** : obtenir des pixels
- **API Presentation** : décrire la structure d'un objet pour l'afficher
- API Authorization Flow : accès restreint
- API Change Discovery : moissonnage
- API Content Search : recherche plein texte
- API Content State : partager une vue précise

<div style="font-size: 60%;">

https://iiif.io/api

</div>

---

![center w:900](https://julsraemy.ch/prezi/assets/iiif-apis-clover.png)

<div style="font-size: 55%;">

_Portfolio of illustrations showing the White bicycles: then and now_ (1896), Northwestern University Libraries, dans la visionneuse Clover

</div>

<!-- 

Les deux API principales dans une visionneuse : l'API Image fournit les pixels (zoom, tuiles), l'API Presentation fournit la structure (pages, ordre, libellés, métadonnées).

-->

---

# API Image : une adresse qui dit tout

`{serveur}/{identifiant}/{region}/{size}/{rotation}/{quality}.{format}`

![center w:620](https://iiif.io/api/image/3.0/img/transformation.png)

<div style="font-size: 55%;">

- **Requête d'image** : https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/full/max/0/default.jpg
- **Informations sur l'image** (JSON-LD) : https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/info.json

</div>

<div style="font-size: 60%;">

https://iiif.io/api/image

</div>

<!-- 

C'est l'image que vous manipulerez dans l'échauffement de cet après-midi (exercice 1). Le info.json annonce 14 296 × 10 614 pixels, le niveau de conformité level2 et des qualités supplémentaires (bitonal, color, gray).

-->

---

# Activité : devinez l'URL

<div style="display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; text-align: center; align-items: end;">
<div><img src="https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/full/250,/0/default.jpg" style="width:100%; outline: 3px solid #465B64;"><br><b>Référence</b><br><code style="font-size:55%">full/250,/0/default.jpg</code></div>
<div><img src="https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/full/80,/0/default.jpg"><br><b>A</b></div>
<div><img src="https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/pct:0,0,50,50/250,/0/default.jpg" style="width:100%"><br><b>B</b></div>
<div><img src="https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/full/250,/90/default.jpg" style="width:75%"><br><b>C</b></div>
<div><img src="https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/full/250,/0/gray.jpg" style="width:100%"><br><b>D</b></div>
</div>

<div style="font-size: 80%;">

Par rapport à la référence, quel paramètre a changé pour chaque variante ?
`.../{region}/{size}/{rotation}/{quality}.{format}`

</div>

<!-- 

2 minutes, à deux. Ne pas montrer la solution avant d'avoir recueilli quelques réponses. Chaque variante ne change qu'un seul paramètre par rapport à la référence ; A est affichée à sa taille réelle (80 pixels de large).

-->

---

# Activité : solution

<div style="font-size: 75%;">

| | Paramètre | URL |
|---|---|---|
| Référence | | `.../full/250,/0/default.jpg` |
| **A** | `size` | `.../full/80,/0/default.jpg` |
| **B** | `region` | `.../pct:0,0,50,50/250,/0/default.jpg` |
| **C** | `rotation` | `.../full/250,/90/default.jpg` |
| **D** | `quality` | `.../full/250,/0/gray.jpg` |

</div>

Une **seule image maîtresse**, toutes les variantes **à la demande** : pas de dérivés préparés à l'avance, et chaque détail se cite par une simple URL.

<div style="font-size: 75%;">

💡 *IIIF Image Inspector* : <https://iiifimage.link/>

</div>

<!-- 

→ Échauffement 1 cet après-midi : vous produirez vous-mêmes ces variantes, avec l'IIIF Image Inspector (https://iiifimage.link/).

-->

---



<div style="width:100%; max-width:1200px; height:600px; margin:0 auto;">
  <iframe 
    src="https://julsraemy.ch/prezi/assets/iiif-image.html?url=https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/info.json" 
    title="Zoom profond sur une image des Archives PTT" 
    style="width:100%; height:100%; border:none;">
  </iframe>
</div>

<div style="font-size: 50%;">

Zoom profond à partir du seul `info.json` : https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/info.json

</div>

---

# Pyramide d'images

<div style="width:100%; max-width:1150px; height:470px; margin:0 auto;">
  <iframe src="https://pages.allmaps.org/iiif-pyramid/embed/?url=https%3A%2F%2Fiiif.micr.io%2FhsdOg&amp;layout=split&amp;header=1&amp;controls=1&amp;minimaps=1&amp;table=1&amp;grid=1&amp;figure=0&amp;sync=1&amp;scrollZoom=0&amp;tilt=right&amp;pyramidLayout=stacked#v=1&amp;image=0%2C0%2C1.557942287&amp;pyramid=0%2C0%2C1.128589247&amp;level=8&amp;layout=split&amp;split=50&amp;tilt=right&amp;arrangement=stacked&amp;grid=1&amp;figure=0&amp;sync=1" title="Allmaps IIIF Pyramid" style="width:100%; height:100%; border:0" loading="lazy" allowfullscreen></iframe>
</div>

<div style="font-size: 55%;">

Allmaps IIIF Pyramid : https://pages.allmaps.org/iiif-pyramid/

</div>

<!-- 

La pyramide est une représentation multirésolution de l'image (JPEG2000, TIFF pyramidal). La visionneuse ne demande que les tuiles visibles au niveau de zoom courant : c'est ce qui rend le zoom profond fluide, même pour une image de 150 mégapixels.

-->

---

# API Image : de la version 2.1 à la 3.0

<div style="font-size: 70%;">

| | [Image API 2.1](https://iiif.io/api/image/2.1/) | [Image API 3.0](https://iiif.io/api/image/3.0/) |
|---|---|---|
| Taille maximale (`size`) | `full` ou `max` | `max` uniquement |
| Agrandissement | selon le serveur | explicite, avec `^` (`^max`, `^1000,`) |
| Taille canonique | `w,` (ou `full`) | `w,h` (ou `max`) ; `w,` fonctionne toujours |
| Identifiant / type | `@id` | `id`, `type` (`ImageService3`) |
| Conformité (`profile`) | liste : URI du niveau (0, 1 ou 2), puis options | une seule valeur : `level0`, `level1` ou `level2` |
| Options en plus | dans `profile` | `extraFeatures`, `extraFormats`, `extraQualities` |

- **2.1** : [.../full/full/0/default.jpg](https://www.e-manuscripta.ch/i3f/V21/2886901/full/full/0/default.jpg) (e-manuscripta)
- **3.0** : [.../full/max/0/default.jpg](https://iiif.ptt-archiv.ch/iiif/3/P-38-2-1851-08.jp2/full/max/0/default.jpg) (Archives PTT)

</div>

<!-- 

full et max : en 2.1, full est valide pour size, et son remplacement par max en 3.0 est déjà annoncé. full reste valable pour la région (full/max = région entière, taille maximale).

max ne veut pas dire « taille d'origine », mais la plus grande taille que le serveur accepte de livrer sans agrandissement. L'image des Archives PTT mesure 14 296 × 10 614 pixels, mais son info.json annonce maxArea: 10000000 : max renvoie environ 10 mégapixels.

Taille canonique, en clair : on peut demander la même image de plusieurs façons, comme une adresse postale écrite avec ou sans abréviations. La forme canonique est l'écriture de référence. Pour un ordinateur, deux adresses différentes sont deux demandes différentes : si tout le monde écrit la même, le serveur prépare l'image une fois et la ressert (cache).

Ce qui change (w = largeur, h = hauteur) : en 2.1, on donne la largeur (894,) et le serveur calcule la hauteur, ici 663,74, donc 663 ou 664 selon l'arrondi. En 3.0, on recopie les deux valeurs de l'info.json (894,663). Une visionneuse le fait toute seule ; à la main, w, reste plus pratique et fonctionne très bien en 3.0 (obligatoire aux niveaux 1 et 2).

Exemple à venir : le 843, de l'Art Institute of Chicago est le même pour toutes les images, alors que la hauteur change d'une œuvre à l'autre.

-->

---

# API Presentation

L'API Presentation est un service web en **JSON-LD** qui décrit la **structure** et la **mise en page** d'un objet ou d'une collection, afin de piloter une expérience de consultation à distance.

<div style="font-size: 85%;">

- **Collection** : un regroupement ordonné de Manifests (ou de Collections)
- **Manifest** : un objet (livre, photographie, film, album)
- **Canvas** : une vue (page, face, plan)
- **Range** : une partie structurée (chapitre, article, rubrique)

</div>

<div style="font-size: 60%;">

https://iiif.io/api/presentation

</div>

<!-- 

Le but de l'API Presentation est l'affichage. Les métadonnées qu'elle contient sont destinées aux humains, pas à la description sémantique : c'est le rôle de Linked Art, que l'on verra plus loin.

-->

---

# Les ressources de l'API Presentation

![center w:1000](https://julsraemy.ch/prezi/assets/iiif-presentation-kaiser.svg)

<!-- 

À gauche, le modèle : une Collection regroupe des Manifests (et d'autres Collections) ; un Manifest contient des conteneurs ; sur chaque conteneur, une annotation de type painting « peint » un contenu (image, son, vidéo, 3D). Les Ranges (structures) regroupent des conteneurs pour former une table des matières.

Le conteneur est le Canvas depuis la version 2.1 ; la version 4.0 y ajoute la Timeline (temps seul) et la Scene (espace 3D). En version 2.1, une Sequence se glissait entre le Manifest et les Canvases ; elle a disparu en 3.0.

À droite, le même modèle sur le fil rouge.

-->

---

# Le Manifest d'Isabelle Kaiser

<style scoped>
pre { white-space: pre-wrap; }
</style>

<div style="display: flex; gap: 24px; align-items: center;">
<div style="flex: 1.3; font-size: 46%;">

```json
{
  "@context": "http://iiif.io/api/presentation/2/context.json",
  "@id": "https://www.e-rara.ch/i3f/v20/30561631/manifest",
  "@type": "sc:Manifest",
  "label": "Sous les étoiles",
  "metadata": [
    { "label": "Titel", "value": "Sous les étoiles : poésies / Isabelle Kaiser" },
    { "label": "Autor, Beteiligte", "value": "Kaiser, Isabelle [1866-1925] " },
    { "label": "Impressum", "value": "Genève : H. Georg, libraire-éditeur, 1890" },
    { "label": "Besitzende Institution", "value": "Zentralbibliothek Zürich, CFM K 955" },
    { "label": "DOI", "value": "https://doi.org/10.3931/e-rara-139152" }
  ],
  "attribution": "e-rara, the platform for digitized rare books from Swiss institutions",
  "seeAlso": {
    "@id": "https://www.e-rara.ch/oai?verb=GetRecord&metadataPrefix=mets&identifier=30561631",
    "format": "application/xml",
    "label": "METS"
  },
  "service": [{ "profile": "http://iiif.io/api/search/1/search", "label": "Search within this manifest" }],
  ...
}
```

</div>
<div style="flex: 1; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/iiif-frag-manifest.svg" alt="Schéma : le Manifest et ses principales propriétés" style="max-width: 100%; max-height: 480px;">
</div>
</div>

<div style="font-size: 55%;">

Manifest IIIF : https://www.e-rara.ch/i3f/v20/30561631/manifest

</div>

<!-- 

Extrait simplifié. À commenter :
- label et metadata : des paires libellé/valeur pour l'affichage, ici en allemand.
- L'autrice est une chaîne de caractères, pas un lien vers une autorité (GND, Wikidata) : la visionneuse ne « sait » pas qui est Isabelle Kaiser.
- seeAlso renvoie vers une notice METS lisible par une machine.
- service : le Manifest annonce un service de recherche plein texte (Content Search API 1.0), mais il ne fonctionne pas (en orange dans le schéma). Déclarer un service ne suffit pas, encore faut-il qu'il réponde.
- Aucune propriété license : les conditions d'utilisation ne sont pas exprimées de manière lisible par une machine (on y revient dans la partie droits).

-->

---

# Une table des matières : les Ranges

<div style="display: flex; gap: 24px; align-items: center;">
<div style="flex: 1.2; font-size: 50%;">

```json
"structures": [
  {
    "@id": "https://www.e-rara.ch/i3f/v20/30561631/range/30561631",
    "@type": "sc:Range",
    "label": "Table of Contents",
    "viewingHint": "top",
    "ranges": [
      "https://www.e-rara.ch/i3f/v20/30561631/range/30594483",
      "https://www.e-rara.ch/i3f/v20/30561631/range/30594484",
      ...
    ]
  },
  {
    "@id": "https://www.e-rara.ch/i3f/v20/30561631/range/30594483",
    "@type": "sc:Range",
    "label": "Vorderdeckel",
    "canvases": [
      "https://www.e-rara.ch/i3f/v20/30561631/canvas/30561632",
      ...
    ]
  },
```

</div>
<div style="flex: 1; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/iiif-frag-ranges.svg" alt="Schéma : la table des matières du Manifest Kaiser en Ranges" style="max-width: 100%; max-height: 490px;">
</div>
</div>

<div style="font-size: 55%;">

Manifest IIIF : https://www.e-rara.ch/i3f/v20/30561631/manifest

</div>

<!-- 

Le Manifest Kaiser contient 168 Canvases et une structure de Ranges : c'est ce qui permet aux visionneuses d'afficher nativement la table des matières (montrée tout à l'heure dans Clover).

→ Exercice b : e-periodica a fait un autre choix, avec un Manifest par niveau (volume, article). Vous comparerez les deux modélisations.

-->

---

# Versions principales du protocole Presentation API

<div style="font-size: 72%;">

| | [Presentation API 2.1](https://iiif.io/api/presentation/2.1/) | [Presentation API 3.0](https://iiif.io/api/presentation/3.0/) | [Presentation API 4.0](https://iiif.io/api/presentation/4.0/) (bêta) |
|---|---|---|---|
| Identifiant / type | `@id`, `@type` (`sc:Manifest`) | `id`, `type` (`Manifest`) | inchangé |
| Libellés | chaînes simples | multilingues (`{"fr": [...]}`) | inchangé |
| Droits | `license`, `attribution` | `rights`, `requiredStatement` | inchangé |
| Page web associée | `related` | `homepage` | inchangé |
| Conteneurs | `Canvas` | `Canvas` (avec durée possible) | `Timeline`, `Canvas`, **`Scene`** |
| Contenus | images uniquement | images, **audio, vidéo** | images, audio, vidéo, **3D** |
 
</div>

<div style="font-size: 75%;">

e-rara expose encore la version 2.1 de l'API Presentation. La plupart des clients (visionneuses et lecteurs) récents lisent la 2.1 et la 3.0 ; certains comprennent déjà la version 4.0 (cf. https://iiif.io/api/cookbook/recipe/matrix/). 

</div>

<!-- 

Point utile pour l'après-midi : vous croiserez les versions 2.1 et 3.0 selon les institutions. La version 3 est plus cohérente et internationale (libellés multilingues), et c'est elle qui ouvre IIIF à l'audiovisuel. La version 4.0 (encore en version de travail, 4.0.0-draft) garde les propriétés de la 3.0 et généralise la notion de conteneur pour accueillir la 3D.

-->

---

# Presentation API 4.0 : trois conteneurs

Un **conteneur** (_Container_) est le cadre de référence dans lequel on « peint » les contenus au moyen d'annotations (`motivation: painting`).

<div style="font-size: 85%;">

| Conteneur | Cadre de référence | Dimensions | Exemple |
|---|---|---|---|
| **`Timeline`** | temps seul | `duration` | un enregistrement sonore |
| **`Canvas`** | plan 2D borné, temps optionnel | `width`, `height` (`duration`) | une page, une photographie, un film |
| **`Scene`** | espace 3D illimité, temps optionnel | axes x, y, z (`duration`) | un objet en 3D |

</div>

Une `Scene` peut aussi contenir des caméras, des lumières, des sources sonores et des transformations (échelle, rotation, translation).

<div style="font-size: 60%;">

https://iiif.io/api/presentation/4.0/#containers

</div>

<!-- 

En 3.0, tout était peint sur un Canvas, même le son (un Canvas avec seulement une durée). La 4.0 rend ce choix explicite : la Timeline pour ce qui n'a qu'une dimension temporelle, le Canvas pour le plan, la Scene pour l'espace. Le principe reste le même que celui du Manifest Kaiser : des annotations de type painting placent les contenus dans un conteneur. C'est le principe E de LOUD (peu d'exceptions, des modèles cohérents) appliqué à la 3D.

-->

---

 ![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## 4. Linked Open Usable Data (LOUD)

---

# Linked Open Usable Data (LOUD)

## Données ouvertes liées et utilisables

* Terme proposé par **Robert Sanderson** [2018, 2019] pour **concrétiser l'intention du web sémantique de manière pragmatique**, en s'appuyant sur des spécifications communautaires fondées sur **JSON-LD**.

* LOUD vise d'abord les **développeur·euse·s**, qui créent les outils et services (visionneuses, portails, outils d'annotation) par lesquels le public accède ensuite aux données.

<div style="font-size: 60%;">

[Sanderson 2018; Raemy 2024]

</div>

<!-- 

Le message central : LOD n'est pas faux, mais il manque souvent la lettre U, pour Usable. Ce sont les développeur·euse·s qui transforment des données en services ; si les données sont trop difficiles à exploiter, rien ne se construit dessus.

-->

---

![bg opacity:.12](https://iiif.dasch.swiss/0812/276uIbjSulF-k5RrtYZ3LUA.jpx/full/max/0/default.jpg)

# Cinq principes de conception

<div style="font-size: 85%;">

**A.** La bonne abstraction en fonction du public
**B.** Peu d'obstacles à l'entrée
**C.** Compréhensible par introspection
**D.** Documentation comportant des exemples concrets
**E.** Peu d'exceptions, mais de nombreux modèles cohérents

</div>

<div style="font-size: 60%;">

https://linked.art/loud

</div>

<!-- 

A) Privilégier les cas d'usage plutôt que la rigueur ontologique pure.
B) Les données doivent être faciles à utiliser : plus c'est simple, plus il y a de réutilisation.
C) On doit pouvoir comprendre les données simplement en les lisant, sans documentation externe.
D) Une documentation riche avec des exemples qui fonctionnent.
E) Des motifs récurrents plutôt que des cas particuliers : on apprend une fois, on applique partout.

-->

---

# Les principes en pratique

<div style="font-size: 78%;">

| Principe | Exemple vu aujourd'hui |
|---|---|
| **A.** Abstraction | Le Manifest décrit _ce qu'il faut afficher_, pas toute la sémantique de l'objet |
| **B.** Obstacles | Une image se manipule avec une URL, dans un simple navigateur |
| **C.** Introspection | `"type": "Manifest"`, `"label"`, `"items"` : le JSON se lit presque comme du texte |
| **D.** Documentation | Le [IIIF Cookbook](https://iiif.io/api/cookbook/) : des recettes testées dans plusieurs visionneuses |
| **E.** Cohérence | Collection → Manifest → Canvas → Annotation : le même motif à chaque niveau |

</div>

<!-- 

Relier chaque principe à ce qu'on vient de voir, pour que les principes ne restent pas abstraits. Comparer au passage avec une requête SPARQL sur une ontologie complexe (bloc 1) : même ambition, mais pas le même niveau d'obstacles.

-->

---

![bg center width:45% opacity:0.05](https://json-ld.org/images/json-ld-logo.png) 

# Écosystème LOUD

<div style="font-size: 83%;">

## IIIF

* Partager et afficher des contenus (images, audio, vidéo) au moyen d'API. Les métadonnées sémantiques sont reliées via `seeAlso`.

## Web Annotation Data Model

* Une norme W3C pour produire et partager des annotations (transcriptions, commentaires, étiquettes) d'une plateforme à l'autre.

## Linked Art

* Un profil d'application de CIDOC-CRM et des points de terminaisons d'API pour **décrire sémantiquement** le patrimoine culturel, y compris des ressources et services IIIF.

</div>

---

# Annotations : un exemple (PIA)

![center width:750px](https://julsraemy.ch/prezi/assets/pia_iiif_mirador.png)

<div style="font-size: 60%;">

Annotations produites par apprentissage automatique (détection d'objets) et affichées dans Mirador. Projet _Participatory Knowledge Practices in Analogue and Digital Image Archives_ (PIA) [Cornut et al. 2023]

</div>

<!-- 

IIIF lui-même réutilise le Web Annotation Data Model : dans un Manifest, l'image est « peinte » sur le Canvas par une annotation (motivation painting). Les transcriptions, commentaires ou étiquettes générées par l'IA sont d'autres annotations sur le même Canvas.

-->

---

# Preuve de concept LOUD : un album, plusieurs couches

<div style="display: flex; gap: 28px; align-items: center;">
<div style="flex: 1.35; text-align: center;">
  <video controls loop style="width: 100%; height: auto;">
    <source src="https://julsraemy.ch/prezi/assets/mirador-album-layers.mp4" type="video/mp4">
    Your browser does not support the video tag.
  </video>
</div>
<div style="flex: 1; font-size: 68%;">

**Album 31** (SGV_10A_00031), famille Kreis, 1926-1928, Fonds photographique de l'Anthropologie culturelle suisse (ACS), Bâle

- Une page, plusieurs **états** : avec ou sans papier de protection (_mit Schutz_), avec une photographie volante (_mit Zusatz_)
- Un seul `Canvas` par page, les captures en **`Choice`** : 86 Canvases, dont 40 avec plusieurs couches
- Images servies par deux serveurs (Memobase en Image API 2.1, hostiiing en 3.0) dans le même Manifest

</div>
</div>

<div style="font-size: 55%;">

Manifest IIIF : https://julsraemy.ch/hostiiing/manifests/SGV_10A_00031_layers.json | [Cornut & Raemy 2026a]

</div>

<!-- 

Une preuve de concept issue du projet PIA. Dans l'archive, l'album est décrit en « album → page → photographie », avec une image par page. Mais une page n'est pas une seule chose : on peut abaisser ou relever le papier de protection, et certaines photographies sont volantes. Le Manifest « layers » garde tous ces états sur un même Canvas grâce au Choice de l'API Presentation : dans Mirador, on passe d'une couche à l'autre (vidéo, page 5 : quatre états).

Au passage, l'interopérabilité à l'œuvre : la capture par défaut vient de Memobase en Image API 2.1, les variantes d'un autre serveur en 3.0, et le Choice les combine sans difficulté.

-->

---

# Preuve de concept LOUD : IIIF ↔ Linked Art

![center w:1050](https://julsraemy.ch/prezi/assets/euromed2026/iiif-photoalbum-workflow.svg)

<div style="font-size: 68%;">

- **IIIF → Linked Art** : le `seeAlso` du Manifest pointe vers la [description Linked Art de l'album](https://julsraemy.ch/hostiiing/objects/SGV_10A_00031.json) (`HumanMadeObject`, classé « photo album » dans le Getty AAT, produit entre 1926 et 1928)
- **Linked Art → IIIF** : la description renvoie par `subject_of` aux **trois Manifests** de l'album (images individuelles, pages, couches)
- Un tableur rempli par les curateur·rice·s suffit ; le reste est généré et validé à chaque modification

</div>

<div style="font-size: 55%;">

Schéma : [Cornut & Raemy 2026b] | Outil : [iiif-photoalbum](https://github.com/Participatory-Image-Archives/iiif-photoalbum) [Raemy 2026b], construit avec [iiif-prezi3](https://iiif-prezi.github.io/iiif-prezi3/)

</div>

<!-- 

Comment produire ce genre de Manifest sans tout écrire à la main ? La partie humaine : les curateur·rice·s indiquent dans un tableur quelles images sont des couches d'une même page. La partie automatisée, à chaque modification : l'outil trouve chaque image, lit sa taille, vérifie que les couches concordent, produit trois Manifests par album et, en option, une description Linked Art, puis valide le tout (validateur IIIF, réponse de chaque image). Enfin, la publication sous des URL stables, lisibles dans n'importe quelle visionneuse IIIF.

C'est exactement le motif des diapos précédentes, mais sur des données réelles : seeAlso dans un sens, subject_of dans l'autre. Deux API différentes, reliées dans les deux sens.

-->

---

 ![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## 5. Linked Art

---

# Linked Art

<div style="display: flex; justify-content: center; align-items: center; gap: 20px; width: 100%;">
    <div style="text-align: center; width: 40%;">
        <img src="https://julsraemy.ch/prezi/assets/Linked_Art_logo.png" alt="Logo Linked Art" style="width:90%; max-width:600px; height:auto;">
        <div style="font-size: 50%;"> 
            <a href="https://linked.art" target="_blank">https://linked.art</a>
        </div>
    </div>
    <div style="text-align: center; width: 60%;">
        <img src="https://julsraemy.ch/prezi/assets/linked-art-rijks-2023.jpeg" alt="Participant·e·s de la rencontre Linked Art à Amsterdam (2023)" style="width: 90%; height: auto;">
        <div style="font-size: 60%;">
Rencontre éditoriale et événement de promotion Linked Art à Amsterdam (2023)
        </div>
    </div>
</div>

<!-- 

Linked Art est une communauté (musées, bibliothèques, archives, universités) qui développe un modèle de données partagé pour décrire le patrimoine culturel. Né dans le monde des musées d'art, il s'ouvre aujourd'hui à d'autres types de collections.

-->

---

# Des niveaux d'abstraction

<div style="font-size: 85%;">

| Niveau | Linked Art |
|---|---|
| **Modèle conceptuel** | [CIDOC Conceptual Reference Model](https://www.cidoc-crm.org/) (CRM) |
| **Ontologie** | Encodage RDF de CRM 7.1, avec quelques extensions |
| **Vocabulaires** | [Getty](https://www.getty.edu/research/tools/vocabularies/) (AAT, ULAN, TGN), mais aussi Wikidata, GND, etc. |
| **Profil** | Patrimoine culturel, d'abord les objets des musées d'art |
| **API** | JSON-LD, architecture REST |

</div>

<!-- 

C'est le principe A (la bonne abstraction) appliqué : CIDOC-CRM est très puissant mais très abstrait. Linked Art en sélectionne un sous-ensemble et le rend précis grâce aux vocabulaires contrôlés : le lien direct avec le bloc 1 de Baptiste.

-->

---

# Linked Art vu de 50 000 pieds

![center](https://julsraemy.ch/prezi/assets/linkedart_50k_feet.svg)

<div style="font-size: 60%;">

[Raemy et al. 2023, adapté de Sanderson 2018]

</div>

<!-- 

Les grandes entités : objets, œuvres (contenus), personnes et groupes, lieux, concepts, événements. Toutes reliées entre elles et aux vocabulaires contrôlés.

-->

---

# Le fil rouge en Linked Art, en bref

![center w:1100](https://julsraemy.ch/prezi/assets/la-kaiser-graph.svg)

<div style="font-size: 55%;">

Vue simplifiée. Couleurs reprises des diagrammes de https://linked.art : personnes et groupes en rose, objet physique en brun, texte en jaune, numérique en bleu clair, événements en bleu, vocabulaires en orange.

</div>

<!-- 

Lire le graphe de gauche à droite : une personne crée un texte, un exemplaire physique porte ce texte, et une ressource numérique (le Manifest IIIF) a pour sujet cet exemplaire. Chaque entité est reliée à des autorités (Wikidata, GND) ou à des vocabulaires (Getty AAT). Le seul lien en pointillé vient de IIIF : le seeAlso du Manifest qui renvoie à la description Linked Art.

Les diapos suivantes montrent le JSON-LD correspondant ; pas besoin de tout lire, ce graphe suffit à suivre.

-->

---

# Le fil rouge en Linked Art : la personne

<div style="display: flex; gap: 24px; align-items: center;">
<div style="flex: 1.2; font-size: 50%;">

```json
{
  "@context": "https://linked.art/ns/v1/linked-art.json",
  "id": "https://example.org/person/kaiser",
  "type": "Person",
  "_label": "Isabelle Kaiser",
  "identified_by": [
    { "type": "Name", "content": "Isabelle Kaiser",
      "classified_as": [
        { "id": "http://vocab.getty.edu/aat/300404670",
          "type": "Type", "_label": "Primary Name" } ] }
  ],
  "equivalent": [
    { "id": "http://www.wikidata.org/entity/Q118108", "type": "Person" },
    { "id": "https://d-nb.info/gnd/116026650", "type": "Person" }
  ],
  "born": {
    "type": "Birth",
    "timespan": {
      "type": "TimeSpan",
      "begin_of_the_begin": "1866-10-01T00:00:00Z",
      "end_of_the_end": "1866-10-02T23:59:59Z"
    },
    "took_place_at": [
      { "id": "http://www.wikidata.org/entity/Q69140",
        "type": "Place", "_label": "Beckenried" } ]
  }
}
```

</div>
<div style="flex: 1; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/la-frag-person.svg" alt="Fragment de graphe : la personne Isabelle Kaiser" style="max-width: 100%; max-height: 490px;">
</div>
</div>

<div style="font-size: 55%;">

Exemple illustratif (URI en `example.org`), d'après [Wikidata](https://www.wikidata.org/wiki/Q118108) et la [GND](https://d-nb.info/gnd/116026650). Modèle : https://linked.art/model/actor/

</div>

<!-- 

À lire avec la salle, sans documentation (principe C, introspection), en suivant le schéma à droite :
- identified_by : le nom, classé comme nom principal grâce à l'AAT ;
- equivalent : la même personne dans Wikidata et la GND, c'est le lien direct avec les autorités du bloc 1 ;
- born : un événement, avec un intervalle de temps et un lieu. Wikidata donne deux dates de naissance (1er et 2 octobre 1866) : le TimeSpan permet d'exprimer cette incertitude au lieu de trancher.

Non montrés ici mais sur le même motif : le décès (died, Beckenried, 17 février 1925) et la profession (classified_as Poets, elle-même classée comme Occupation : la classification à deux niveaux, principe E).

Les trois personnes du fil rouge suivraient exactement le même motif ; les identifiants d'autorité de Jean-Louis Kuffer et de Meret Oppenheim sont à retrouver dans l'exercice e.

-->

---

# Le fil rouge en Linked Art : le texte

<div style="display: flex; gap: 24px; align-items: center;">
<div style="flex: 1.2; font-size: 55%;">

```json
{
  "@context": "https://linked.art/ns/v1/linked-art.json",
  "id": "https://example.org/text/sous-les-etoiles",
  "type": "LinguisticObject",
  "_label": "Sous les étoiles : poésies",
  "classified_as": [
    { "id": "http://vocab.getty.edu/aat/300055931",
      "type": "Type", "_label": "Poetry" }
  ],
  "language": [
    { "id": "http://vocab.getty.edu/aat/300388306",
      "type": "Language", "_label": "French" }
  ],
  "created_by": {
    "type": "Creation",
    "carried_out_by": [
      { "id": "https://example.org/person/kaiser",
        "type": "Person", "_label": "Isabelle Kaiser" }
    ]
  }
}
```

</div>
<div style="flex: 1; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/la-frag-text.svg" alt="Fragment de graphe : le texte Sous les étoiles" style="max-width: 100%; max-height: 470px;">
</div>
</div>

<div style="font-size: 55%;">

Exemple illustratif. Modèle : https://linked.art/model/document/

</div>

<!-- 

Le texte, c'est l'œuvre immatérielle : des poèmes en français, créés par Isabelle Kaiser. La création est un événement (comme la naissance), réalisé par la personne de la diapo précédente, désignée par son URI : on navigue de lien en lien, comme sur le Web.

-->

---

# Le fil rouge en Linked Art : l'exemplaire

<div style="display: flex; gap: 24px; align-items: center;">
<div style="flex: 1.2; font-size: 52%;">

```json
{
  "@context": "https://linked.art/ns/v1/linked-art.json",
  "id": "https://example.org/object/zb-cfm-k-955",
  "type": "HumanMadeObject",
  "_label": "Sous les étoiles (ZB Zürich, CFM K 955)",
  "classified_as": [
    { "id": "http://vocab.getty.edu/aat/300028051",
      "type": "Type", "_label": "Books" }
  ],
  "identified_by": [
    { "type": "Identifier", "content": "CFM K 955",
      "classified_as": [
        { "id": "http://vocab.getty.edu/aat/300311706",
          "type": "Type", "_label": "Call Number" } ] }
  ],
  "carries": [
    { "id": "https://example.org/text/sous-les-etoiles",
      "type": "LinguisticObject",
      "_label": "Sous les étoiles : poésies" }
  ],
  "current_owner": [
    { "id": "http://www.wikidata.org/entity/Q190260",
      "type": "Group", "_label": "Zentralbibliothek Zürich" }
  ]
}
```

</div>
<div style="flex: 1; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/la-frag-object.svg" alt="Fragment de graphe : l'exemplaire de la ZB" style="max-width: 100%; max-height: 470px;">
</div>
</div>

<div style="font-size: 55%;">

Exemple illustratif. Modèle : https://linked.art/model/object/

</div>

<!-- 

L'exemplaire physique conservé à la ZB, avec sa cote, porte (carries) le texte de la diapo précédente. C'est la distinction entre l'œuvre et l'exemplaire, familière en bibliothèque.

Il manque encore un élément : le lien vers la version numérisée et le Manifest IIIF d'e-rara. C'est l'objet des diapos suivantes.

-->

---

# Relier la description et la présentation

![center w:1050](https://julsraemy.ch/prezi/assets/la-iiif-kaiser.svg)

<div style="font-size: 55%;">

Vue simplifiée du motif décrit dans https://linked.art/model/digital/, appliqué à l'exemplaire de la ZB et à sa numérisation sur e-rara.

</div>

<!-- 

IIIF pour voir, Linked Art pour décrire, et des liens dans les deux sens :
- en haut, de Linked Art vers le Manifest IIIF : l'exemplaire a pour sujet un texte (celui du Manifest), porté numériquement par le Manifest lui-même ;
- en bas, de Linked Art vers une image : l'exemplaire est représenté par une image, montrée par une image numérique, elle-même disponible via un service conforme à l'API IIIF Image ;
- en pointillé, de IIIF vers Linked Art : le seeAlso du Manifest.

Les deux diapos suivantes montrent les liens avec le Manifest en JSON.

-->

---

# Linked Art → Manifest IIIF

<style scoped>
pre { white-space: pre-wrap; }
</style>

<div style="display: flex; gap: 24px; align-items: center;">
<div style="flex: 1.2; font-size: 55%;">

```json
{
  "@context": "https://linked.art/ns/v1/linked-art.json",
  "id": "https://example.org/object/zb-cfm-k-955",
  "type": "HumanMadeObject",
  "_label": "Sous les étoiles (ZB Zürich, CFM K 955)",
  "subject_of": [
    {
      "type": "LinguisticObject",
      "digitally_carried_by": [
        {
          "type": "DigitalObject",
          "access_point": [
            { "id": "https://www.e-rara.ch/i3f/v20/30561631/manifest",
              "type": "DigitalObject" }
          ],
          "conforms_to": [
            { "id": "http://iiif.io/api/presentation/",
              "type": "InformationObject" }
          ],
          "format": "application/ld+json;profile='http://iiif.io/api/presentation/2/context.json'"
        }
      ]
    }
  ]
}
```

</div>
<div style="flex: 1; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/la-frag-la2iiif.svg" alt="Fragment de graphe : de l'exemplaire au Manifest IIIF" style="max-width: 100%; max-height: 480px;">
</div>
</div>

<div style="font-size: 55%;">

Exemple illustratif. Modèle : https://linked.art/model/digital/

</div>

<!-- 

Côté Linked Art : le Manifest est une ressource numérique « au sujet » de l'objet (subject_of), comme le serait sa page web. Le Manifest lui-même est le DigitalObject dont access_point donne l'URL ; conforms_to dit qu'il suit l'API Presentation, et format en précise la version (ici 2, puisque e-rara expose la version 2.1).

-->

---

# Manifest IIIF → Linked Art

<div style="display: flex; gap: 24px; align-items: center;">
<div style="flex: 1.2; font-size: 60%;">

```json
{
  "@context": "http://iiif.io/api/presentation/3/context.json",
  "id": "https://example.org/iiif/sous-les-etoiles/manifest",
  "type": "Manifest",
  "label": { "fr": [ "Sous les étoiles : poésies" ] },
  "seeAlso": [
    { "id": "https://example.org/object/zb-cfm-k-955",
      "type": "Dataset",
      "label": { "fr": [ "Description Linked Art" ] },
      "format": "application/ld+json",
      "profile": "https://linked.art/ns/terms" }
  ],
  "items": [ ... ]
}
```

</div>
<div style="flex: 1; text-align: center;">
<img src="https://julsraemy.ch/prezi/assets/la-frag-iiif2la.svg" alt="Fragment de graphe : du Manifest IIIF à la description Linked Art" style="max-width: 100%; max-height: 470px;">
</div>
</div>

<div style="font-size: 55%;">

Exemple illustratif (Manifest fictif en version 3.0). Recette : https://iiif.io/api/cookbook/recipe/0053-seeAlso/ | Profils : https://iiif.io/api/registry/profiles/

</div>

<!-- 

Côté IIIF : un Manifest fictif en version 3.0 qui renvoie à la description sémantique par seeAlso, avec le profil Linked Art enregistré dans le registre IIIF. Le vrai Manifest e-rara (version 2.1) n'a pas ce lien : son seeAlso pointe vers une notice METS.

Deux liens réciproques : IIIF pour voir, Linked Art pour décrire. C'est le cœur de l'approche LOUD. → Exercice d : vous retrouverez ce même motif dans des données réelles, sur LUX.

-->

---


# LUX : Yale Collections Discovery

![bg opacity:.16](https://library.yale.edu/sites/default/files/beinecke720.jpeg)
![bg opacity:.16](https://britishart.yale.edu/sites/default/files/img/overview/2020-06/2016EF11.572_D8.jpg)
![bg opacity:.16](https://th-thumbnailer.cdn-si-edu.com/DZU5wD7JlgYEjvqC0RGXWZ_45EM=/1000x750/filters:no_upscale()/https://tf-cmsv2-smithsonianmag-media.s3.amazonaws.com/filer/fa/49/fa494e15-0d54-403d-9c50-3af1c5890780/ypmarexhgreathall001web.jpg)
![bg opacity:.16](https://artgallery.yale.edu/sites/default/files/styles/max_2600x2600/public/2023-03/2023-ag-exb-4581-0003-pub.jpg)

LUX offre un accès unifié, fondé sur des standards ouverts (Linked Art, IIIF), à plus de 42 millions de ressources des musées, archives et bibliothèques de l'Université Yale :

- Yale University Library
- Yale Center for British Art
- Yale Peabody Museum
- Yale University Art Gallery

<div style="font-size: 60%;">

[Metcalfe Hurst 2023; Raemy & Sanderson 2024]
https://lux.collections.yale.edu/

</div>

---

<div style="text-align: center;">
  <video controls loop style="width: 100%; max-width: 900px; height: auto;">
    <source src="https://julsraemy.ch/prezi/assets/lux-demo.mp4" type="video/mp4">
    Your browser does not support the video tag.
  </video>
</div>

<div style="font-size: 50%;">

- https://lux.collections.yale.edu/view/object/a6b227ab-ce9c-49af-bcc4-0d2c7b63ced3 (HTML)
- https://lux.collections.yale.edu/data/object/a6b227ab-ce9c-49af-bcc4-0d2c7b63ced3 (JSON-LD Linked Art)

</div>

<!-- 

Le même objet existe en deux représentations : une page pour les humains, des données Linked Art pour les machines. C'est le JSON-LD qui alimente l'interface, y compris les filtres et facettes. → Exercices d (LUX) et e (Wikidata comme hub entre autorités et ressources IIIF).

-->

---

 ![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## 6. Droits et limites

---

# Trois personnes, trois situations juridiques

<div style="font-size: 85%;">

| Personne | Statut | Conséquence |
|---|---|---|
| **Isabelle Kaiser** (1866-1925) [Q118108](https://www.wikidata.org/entity/Q118108) | Domaine public | Œuvre réutilisable librement |
| **Jean-Louis Kuffer** (1947-) [Q3166832](https://www.wikidata.org/entity/Q3166832) | Sous droits | Métadonnées ouvertes, images restreintes |
| **Meret Oppenheim** (1913-1985) [Q61594](https://www.wikidata.org/entity/Q61594) | Sous droits jusqu'en 2055 | Œuvres très documentées, peu d'images réutilisables |

</div>

<!-- 

Ce sont les trois personnes du fil rouge de l'après-midi. L'interopérabilité technique ne dit rien des droits : un Manifest peut être parfaitement lisible et pointer vers des images qu'on n'a pas le droit de réutiliser, ou inversement une œuvre du domaine public peut être entourée de restrictions abusives.

-->

---

# Copyfraud

> Le fait de revendiquer un droit d'auteur sur des contenus qui appartiennent au domaine public.

- Mentions « © Musée X » sur des reproductions fidèles d'œuvres du domaine public
- Conditions d'utilisation qui restreignent une réutilisation que la loi autorise
- Dans l'UE, les reproductions d'œuvres d'art visuel du domaine public ne sont pas protégées, sauf création originale (directive 2019/790, art. 14)

**À vous de juger** : œuvre, statut juridique, mention affichée. Concordent-ils ?

<div style="font-size: 60%;">

[Mazzone 2006]
Exemple : [Carnegie Museum of Art](https://collection.carnegieart.org/objects/21c30ae4-b135-4d61-aec9-7f78286ce114)

</div>

<!-- 

Démo en direct : ouvrir la page Carnegie dans un onglet et laisser la salle relever trois choses : l'œuvre et la date de décès de l'artiste (donc son statut juridique), puis la mention de droits ou les conditions d'utilisation affichées pour l'image. Question : la mention est-elle justifiée ? Que pourrait afficher le musée à la place (Public Domain Mark, CC0) ? Transition vers la diapo suivante : exprimer ces droits de manière lisible par une machine.

Le copyfraud n'est pas toujours intentionnel : il vient souvent de mentions génériques appliquées à toute une collection, sans distinguer ce qui est sous droits de ce qui ne l'est pas.

En Suisse, l'art. 2 al. 3bis LDA (révision de 2020) protège les photographies d'objets tridimensionnels même sans caractère individuel, mais pas les reproductions d'objets en deux dimensions comme les pages d'un livre ou une peinture.

-->

---

# Des droits lisibles par une machine

<div style="font-size: 70%;">

```json
"rights": "http://creativecommons.org/publicdomain/mark/1.0/",
"requiredStatement": {
  "label": { "fr": [ "Attribution" ] },
  "value": { "fr": [ "Zentralbibliothek Zürich, CFM K 955, via e-rara" ] }
}
```

</div>

- `rights` (API Presentation 3) : un URI [Creative Commons](https://creativecommons.org/) ou [RightsStatements.org](https://rightsstatements.org/)
- `requiredStatement` : le texte à afficher obligatoirement
- Le Manifest Kaiser **n'exprime pas** ses conditions d'utilisation de manière lisible par une machine

<!-- 

Exemple fictif de ce que pourrait contenir le Manifest Kaiser en version 3. Une visionneuse ou un agrégateur peut alors afficher automatiquement le bon logo et filtrer sur les ressources réutilisables. Sans cette information, la personne qui réutilise doit aller lire les conditions sur le site.

-->

---

# Quand la protection contre les robots casse l'interopérabilité

- Une plateforme publie des Manifests IIIF pour ses journaux du domaine public...
- ...mais un **défi anti-robots** (p. ex. Cloudflare) exige un navigateur qui exécute du JavaScript
- Une visionneuse tierce ou un agrégateur récupère le JSON directement (requête _cross-origin_, CORS) : **erreur 403**
- La ressource reste visible sur le site, mais **n'est plus réutilisable ailleurs**

### Pistes

<div style="font-size: 80%;">

Exempter les chemins IIIF des défis (avec une limitation de débit), garder les en-têtes CORS, proposer l'API Change Discovery ou des exports en masse, documenter publiquement une politique d'accès

</div>

<!-- 

Cas observé sur e-newspaperarchives.ch. Montre que l'interopérabilité dépend aussi de l'infrastructure et de la gouvernance, pas seulement des standards. La pression des robots d'IA sur les sites patrimoniaux rend ce problème de plus en plus fréquent.

-->

---

# Quand un filtre devant l'API restreint les tailles d'images

<div style="font-size: 75%;">

L'**Art Institute of Chicago** filtre les tailles d'images entières avec un _worker_ Cloudflare, pour soulager son serveur d'images (Cantaloupe) :

```
https://www.artic.edu/iiif/2/{identifier}/full/843,/0/default.jpg
```

- Recommandé : **`843,`**, la taille la plus courante sur leur site, donc probablement **déjà en cache**, par exemple : https://www.artic.edu/iiif/2/1542469c-b658-6e13-5701-dad656f51733/full/843,/0/default.jpg ([Hiroshige, 1855](https://www.artic.edu/artworks/130579/), CC0)
- Image entière : `112,` `200,` `400,` `600,` `800,` `843,` ; domaine public : aussi `1200,` et `1686,`
- Pourquoi 843 ? Un usage lié aux [recommandations des musées d'art nord-américains](https://aamd.org/document/guidelines-for-the-use-of-copyrighted-materials-and-works-of-art-by-art-museums) (AAMD) sur les œuvres sous droits, fondées sur le _fair use_ **états-unien**
- Les **tuiles** annoncées dans l'`info.json` restent autorisées : le zoom profond est censé fonctionner
- Un compromis : moins de charge, mais un lien avec `1000,` ou `full` **peut ne plus fonctionner**

https://api.artic.edu/docs/#image-sizes

</div>



<!-- 

Exemple vécu : dans plusieurs de mes anciennes présentations, les images demandées en 1000, ou en full ont dû être remplacées par 843,. La syntaxe de l'API Image permet de demander d'autres tailles, mais le serveur décide de ce qu'il accepte.

Contrairement à la diapo précédente, la restriction est documentée publiquement : une personne qui développe un outil peut s'y adapter. Le musée a explicitement cherché à préserver l'usage avec les outils IIIF, en laissant passer les tuiles prévues par l'info.json. La liste des tailles entières correspond à celles de ses propres produits : un outil IIIF générique qui demande une autre taille ne lit pas cette documentation.

Raison invoquée par l'équipe : éviter que le serveur Cantaloupe soit submergé de requêtes. Elle dit avoir constaté une amélioration environ un mois après la mise en place, et a demandé à la communauté si ce worker, écrit sur mesure, pourrait servir à d'autres.

Les deux mécanismes peuvent se cumuler : le 3 décembre 2026, une requête hors navigateur (curl) vers l'info.json et vers l'image en 843, recevait un défi Cloudflare (erreur 403).

-->

---

 ![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## 7. Synthèse et suite

---

# En résumé

<div style="font-size: 85%;">

- **IIIF** : _montrer_, avec des API qui séparent les pixels (Image) de la structure (Presentation)
- **Linked Art** : _décrire_, avec un modèle sémantique relié aux vocabulaires contrôlés
- **LOUD** : rendre les données liées _utilisables_, d'abord pour celles et ceux qui construisent des outils
- **Liens réciproques** entre description et présentation : c'est là que se joue l'interopérabilité
- **Droits et infrastructure** : des standards ouverts ne suffisent pas sans une politique d'accès ouverte

</div>

---

# Des concepts aux exercices

<div style="font-size: 75%;">

| Concept vu ce matin | Echauffement/Exercice |
|---|---|
| Modélisation des métadonnées | **1)** Sémantiser une notice descriptive et ses contextes |
| URL de l'API Image, `info.json` | **2)** Manipuler l'API IIIF Image |
| Manifest, Collection, visionneuses | **a)** Constituer une collection IIIF autour d'Isabelle Kaiser |
| Ranges, granularité | **b)** La structure des Manifests sur e-periodica |
| Liens entre Linked Art et IIIF | **d)** IIIF et Linked Art sur LUX |
| Autorités, Wikidata comme hub | **e)** Interroger Wikidata avec SPARQL |
| Identifiants, redirections, négociation de contenu | **f)** Tester les Cool URIs et les PID |

</div>

<div style="font-size: 80%;">

Fil rouge : **Isabelle Kaiser** ([Q118108](https://www.wikidata.org/wiki/Q118108)), **Jean-Louis Kuffer** ([Q3166832](https://www.wikidata.org/wiki/Q3166832)) et **Meret Oppenheim** ([Q61594](https://www.wikidata.org/wiki/Q61594))

</div>

<!-- 

Rappel de l'organisation : 15 min d'échauffement collectif (1 et 2), puis 60 min en petits groupes sur deux exercices au choix (idéalement un pratique, a ou e, et un d'analyse, b ou d), puis 15 min pour préparer la restitution du bloc 4.

-->


---

 ![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## Sources

---

# Bibliographie

<div style="font-size: 40%;">

Cornut, M., & Raemy, J. A. (2026a). *Rethinking Photo Album Representation Through IIIF*. 11th International Conference on Digital Heritage (EuroMed 2026). https://doi.org/10.48620/103225

Cornut, M., & Raemy, J. A. (2026b, November 4). *Rethinking Photo Album Representation Through IIIF* [Presentation]. 11th International Conference on Digital Heritage (EuroMed 2026), Online. Zenodo. https://doi.org/10.5281/zenodo.23762493

Cornut, M., Raemy, J. A., & Spiess, F. (2023). Annotations as Knowledge Practices in Image Archives: Application of Linked Open Usable Data and Machine Learning. *Journal on Computing and Cultural Heritage*, *16*(4), 1–19. https://doi.org/10.1145/3625301

Cossu, S. (2020, April 27). *IIIF at the Getty: Vision & Tactics*. CNI Spring 2020, Virtual Membership Meeting. https://www.cni.org/wp-content/uploads/2020/03/scossu_iiif_getty_vision_and_tactics_cni_spring_2020.pdf

Mazzone, J. (2006). Copyfraud. *New York University Law Review*, *81*(3), 1026–1100.

Metcalfe Hurst, E. (2023). LUX: Yale Collections Discovery. *ARLIS/NA Multimedia & Technology Reviews*, *2023*(4), 1–4. https://doi.org/10.17613/3hy1-pv45

Raemy, J. A. (2024). *Linked Open Usable Data for Cultural Heritage: Perspectives on Community Practices and Semantic Interoperability* [Doctoral Thesis, University of Basel]. https://hdl.handle.net/20.500.14716/148352

Raemy, J. A. (2026a). _IIIF in Switzerland: A landscape of compatible platforms and engaged institutions_ [Report]. University of Bern. <https://doi.org/10.5281/zenodo.23242983>

Raemy, J. A. (2026b). _iiif-photoalbum_ (Version 1.2.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.23794320

Raemy, J. A., Gray, T., Collinson, A., & Page, K. R. (2023, July 12). *Enabling Participatory Data Perspectives for Image Archives through a Linked Art Workflow* (Poster). Digital Humanities 2023, Graz, Austria. https://doi.org/10.5281/zenodo.7878358

Raemy, J. A., & Sanderson, R. (2024). Analysis of the Usability of Automatically Enriched Cultural Heritage Data. In F. Moral-Andrés, E. Merino-Gómez, & P. Reviriego (Eds.), *Decoding Cultural Heritage: A Critical Dissection and Taxonomy of Human Creativity through Digital Tools* (pp. 69–93). Springer Nature Switzerland. https://doi.org/10.1007/978-3-031-57675-1_4

Sanderson, R. (2018, May 15). *Shout it Out: LOUD*. EuropeanaTech Conference 2018, Rotterdam, the Netherlands. https://www.slideshare.net/Europeana/shout-it-out-loud-by-rob-sanderson-europeanatech-conference-2018

Sanderson, R. (2019, June 27). *The Importance of being LOUD*. https://www.slideshare.net/azaroth42/the-importance-of-being-loud

Snydman, S., Sanderson, R., & Cramer, T. (2015). The International Image Interoperability Framework (IIIF): A community & technology approach for web-based images. *Archiving Conference*, *12*, 16–21. https://doi.org/10.2352/issn.2168-3204.2015.12.1.art00005

</div>

---

![bg opacity:.15](https://iiif.dasch.swiss/0812/3GiQt3LMMgl-ToSOskchDW7.jpx/full/max/0/default.jpg)
![bg opacity:.15](https://iiif.dasch.swiss/0812/276uIbjSulF-k5RrtYZ3LUA.jpx/full/max/0/default.jpg)
![bg opacity:.15](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

# Crédits photographiques

<div style="font-size: 50%;">

Kaiser, Isabelle. _Sous les étoiles : poésies_. Genève : H. Georg, 1890. Zentralbibliothek Zürich, CFM K 955. e-rara. https://doi.org/10.3931/e-rara-139152 (domaine public)

Postverwaltung Generaldirektion. _Tableau des courses postales de l'administration des postes de la Confédération suisse / Kurs-Karte der schweizerischen Postverwaltung_ (postes, chemins de fer, bateaux à vapeur). Août 1851. Archives PTT, P-38-2-1851-08. https://mfk.rechercheonline.ch/pttarchiv:188028 (hors délai de protection)

Lee, Russell. _Grain elevators, Caldwell, Idaho_. Juillet 1941. Diapositive couleur. Farm Security Administration/Office of War Information Color Photographs, Library of Congress, Prints and Photographs Division, LC-DIG-fsac-1a34206. https://hdl.loc.gov/loc.pnp/fsac.1a34206 (aucune restriction de publication connue)

Utagawa Hiroshige (歌川 広重). _Iyo Province: Saijo (Iyo, Saijo)_, de la série _Famous Places in the Sixty Provinces (Rokujuyoshu meisho zue)_. 1855. Gravure sur bois en couleurs, oban. Art Institute of Chicago, don de Mr. et Mrs. Harold G. Henderson, 1965.999. https://www.artic.edu/artworks/130579/ ([CC0](https://creativecommons.org/publicdomain/zero/1.0/))

Images de la diapositive « Les images sont des vecteurs d'information fondamentaux » (domaine public, sauf mention contraire) :

- Van Gogh, Vincent. _Portrait of Joseph Roulin_. J. Paul Getty Museum, Los Angeles. https://www.getty.edu/art/collection/object/103QZR
- Basel, Universitätsbibliothek, UBH Rb 1982. Books as Data. https://n2t.net/ark:24630/gbp1119495675p0.de ([No Copyright – Non-Commercial Use Only](https://rightsstatements.org/vocab/NoC-NC/1.0/))
- PB 3 Papyri. BodmerLab, Université de Genève. https://bodmerlab.unige.ch/fr/constellations/papyri/barcode/1072205288
- _Berliner Tageblatt - 1925-02-16_ Staatsbibliothek zu Berlin - Preußischer Kulturbesitz. via Europeana. https://www.europeana.eu/portal/record/9200355/BibliographicResource_3000096302605.html 


Images du [Fonds photographique de l'Anthropologie culturelle suisse (ACS)](https://www.ekws.ch/), anciennement _Société suisse des traditions populaires_ (SSTP), à Bâle. Licence : CC BY-NC 4.0

- Brunner, Ernst. [Blick auf das Spalentor]. Basel, 1938. SGV_12N_00115. https://ark.dasch.swiss/ark:/72163/1/0812/6mo320CeXUqvWftaKoKPWws
- Brunner, Ernst. [Ringtanz während der Masüras auf der Alp Sura]. Guarda, 1939. SGV_12N_08589. https://ark.dasch.swiss/ark:/72163/1/0812/T6ITgGbkVomteyknedSDsA7
- Brunner, Ernst. [Katze auf einer Mauer]. Ort und Datum unbekannt. SGV_12N_19553. https://ark.dasch.swiss/ark:/72163/1/0812/9Uux7KkDW92sHVgDliEHbwV

</div>
