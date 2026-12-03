---
marp: true
author: Julien A. Raemy
title: Interlinking Cultural Heritage Data with Community-driven Principles and Standards
description: Presentation given in the context of the PIA Ringvorlesung on 8 May 2024 at the University of Basel
keywords: Cultural Heritage, IIIF, Linked Art, LOUD, Community Practices, Semantic Interoperability
image: https://julsraemy.ch/prezi/assets/og/pia-ringvorlesung-2024.jpg
url: https://julsraemy.ch/prezi/pia-ringvorlesung-2024.html
presented: 2024-05-08
event: 'PIA Lecture Series'
place: 'Basel, Switzerland'
theme: beam
paginate: true
_paginate: false
---

<!-- _class: title -->

<!-- header: Julien A. Raemy | **Interlinking Cultural Heritage Data** | [![w:35 CC BY 4.0](https://julsraemy.ch/prezi/assets/cc-by.svg)](https://creativecommons.org/licenses/by/4.0/) -->

<!-- _footer: 70931-01 – PIA Lecture Series | 8th May 2024 -->


# Interlinking Cultural Heritage Data

Julien A. Raemy (Swiss Federal Archives; DaSCH)
[![ORCID](https://img.shields.io/static/v1?label=ORCID&message=0000-0002-4711-5759&color=A6CE39&logo=orcid)](https://orcid.org/0000-0002-4711-5759) [![Google Scholar](https://img.shields.io/static/v1?label=Google%20Scholar&message=Julien%20A.%20Raemy&color=4285F4&logo=googlescholar)](https://scholar.google.ch/citations?user=pGROUG0AAAAJ&hl) [![GitHub](https://img.shields.io/static/v1?label=GitHub&message=julsraemy&color=181717&logo=github)](https://github.com/julsraemy) [![Mastodon](https://img.shields.io/static/v1?label=Mastodon&message=@julsraemy@hcommons.social&color=6364FF&logo=mastodon)](https://hcommons.social/@julsraemy)
70931-01 - PIA Lecture Series | 8th May 2024
University of Basel, Switzerland


<!-- 
Hello everyone, welcome to a new PIA Ringvorlesung session and this time in English where I will be talking about interlinking cultural heritage data and taking examples from my PhD thesis and the PIA research project. 

My name is Julien Raemy, I am a PhD Candidate in Digital Humanities and until March 2024 I worked at officially at the Digital Humanities Lab for the PIA research project. I am still working on my thesis but since last month I work as a Data Scientist at the Swiss Federal Archives and also as a scientific collaborator at DaSCH, the Swiss National Data and Service Center for the Humanities. 

At the end of the session, you can also ask questions in German or in French.

 -->


---

<!-- footer: Preamble -->

![bg opacity:.14](https://iiif.dasch.swiss/0812/3GiQt3LMMgl-ToSOskchDW7.jpx/full/max/0/default.jpg)

# Involvement in PIA

## Role

- PhD Candidate in Digital Humanities, belonged officially to the DHLab (Team B) between February 2021 and March 2024

## Function

- **Revision of the CAS Data Model**: refinement of the data model to meet the requirements of both Cultural Anthropology Switzerland (CAS) and the Participatory Knowledge Practices in Analogue and Digital Image Archives (PIA) research project, as part of the database migration from Salsah to the DaSCH Service Platform (DSP). 
- **Expansion of the digital infrastructure**: contributing to improving the way we store and share cultural heritage resources, making them more easily reusable.

<!-- 

My role within the project has been around the revision of the Cultural Anthropology Swizerland or EKWS data model following the database migration that has been a couple of times mentioned during this lecture series, as well as expanding the digital infrastructure by implementing a series of so-called APIs or application programming interfaces.

 -->

---


![bg opacity:.14](https://iiif.dasch.swiss/0812/3GiQt3LMMgl-ToSOskchDW7.jpx/full/max/0/default.jpg)

# PhD Thesis

## Linked Open Usable Data for Cultural Heritage: Perspectives on Community Practices and Semantic Interoperability

Supervised by: 
- Prof. Dr. Peter Fornaro (University of Basel)
- Prof. Dr. Walter Leimgruber (University of Basel)
- Dr. Robert Sanderson (Yale University)

https://phd.julsraemy.ch

<!-- I am doing my PhD in Digital Humanities on Linked Open Usable Data, with a focus on its (potential) use in the cultural heritage field and the perspectives it could bring in terms of community practices and semantic interoperability. Through the next slides I hope to make clear the meaning of my dissertation title.  -->


---

![bg opacity:.14](https://iiif.dasch.swiss/0812/276uIbjSulF-k5RrtYZ3LUA.jpx/full/2000,/0/default.jpg)

# Agenda

## Interlinking Cultural Heritage Data

- Cultural Heritage Data (10')
- Interlinking Data on the Web (20')
- Linked Open Usable Data (30')
- Conclusion (15')
- Discussion (15')

<!-- 

I will start by a  definition of cultural heritage data, then talk about the ways that data can be interlinked on the web, discuss what is Linked Open Usable Data or LOUD and then it will be time to wrap-up.
 -->

---

![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## Cultural Heritage Data

- Defining Cultural Heritage Data
    - Heterogeneity
    - Knowledge Latency
    - Custodianship
- *Parts of a Body House*

<!-- 

I have divided this definition into three parts and will give one interesting use case dealing with a series of objects and performances, Parts of a Body House, from artist Carolee Schneemann.

 -->

---

<!-- footer: Cultural Heritage Data -->


# $I$ — Defining Cultural Heritage Data


## Heterogeneity 

1. Cultural heritage data refer to digital or data-driven affordances of cultural heritage, embodying **a rich and varied compilation of insights  originating from a variety of disciplines, techniques, traditions, positions and technologies**. It encompasses both tangible and intangible aspects of a society's culture as well as natural heritage. 


Cultural Heritage encompassing tangible, intangible as well as natural dimensions: Cf. UNESCO. Culture for Development Indicators [2014]

<!--  

Heteregenous in two instances, one is the agnosticism of data, where you flatten artefacts into bits, formats. So you have a very diverse arrays of entitites that are on the same level and also thiking of cultural heritage beyond just its materiality. 

"Digital or data-driven affordances" refers to the capabilities and opportunities provided by converting cultural heritage into digital forms. This allows us to access, analyze, and interact with cultural elements through technologicl means. Metadata, Online Exhibitions, you name it. 

Cultural heritage data includes the digitised forms of tangible heritage like buildings and artefacts, intangible heritage such as traditions and music, and natural heritage represented by landscapes and biodiversity.

-->

---

# $II$ — Defining Cultural Heritage Data

## Knowledge Latency

2.  These data, derived from a wide range of disciplines, offer **a latent capacity to support the generation of knowledge** relating to historical time periods, geospatial areas, as well as current and past human and nonhuman activities. 

<!-- 

Every dataset embodies an underlying potential that research and interpretation bring to light. A noticeable divide, especially within cultural heritage, exists between the generation of data, description of it and its use, owing to the diverse array of unforeseen applications.

This second characteristic also highlights the temporal dimension, presenting cultural heritage data as a repository of latent knowledge awaiting discovery and interpretation. Notably, not all artefacts are – or should be – digitised, and even among those that are, (mis)representation and challenges in interconnecting them persist.

-->

---


# $III$ — Defining Cultural Heritage Data

## Custodianship 

3. They are collected, curated and maintained **by various entities** such as libraries, archives, museums, higher education institutions, non-governmental organisations, indigenous communities and local groups as well as by the wider public.

<!-- 

This dimension reinforces the essential role played by a variety of entities, predominantly classic cultural heritage institions sometimes called the GLAM or LAM sector or academic instituitions, in safeguarding and managing resources, ensuring their preservation and accessibility for present and future generations. However, it's crucial to acknowledge the great divide in terms of resources, with indigenous and local communities often facing challenges in custodianship responsibilities.

 -->

---

# _Parts of a Body House_ by Carolee Schneemann

![center](https://artic-web.imgix.net/09fc275f-e14d-4277-af79-17f5b0dcf131/rossenova_difranco_fig01_DRAFT.jpg)

[Rossenova & Di Franco 2022]

<!-- 

I would like now to provide an example of cultural heritage resources from a study and article written by Rossenova and Di Franco examining artists' books, namely on Carolee Schneemann's "Parts of a Body House". 

Carolee Schneemann was an influential artist known for her explorations of the body and sexuality. Artists' books, particularly from the 1960s, have gained recognition as art objects and are typically housed in art libraries rather than in traditional museum spaces. These books present challenges of classification as they can be archival, serial or ephemeral and often defy traditional library and archival norms. The study notes that Schneemann's works are categorised differently in different institutions, highlighting the complexity of integrating such unique art forms into standard collections.


-->

---

<!-- _footer: " " -->

<!-- _header: " " -->


![bg](https://artic-web.imgix.net/d2c4713c-9f2e-4264-92f1-b9635a7cc12c/lozano_di_franco_hero.jpg?rect=1182%2C1037%2C1490%2C838&auto=format%2Ccompress&q=80&fit=crop&crop=faces%2Ccenter&w=3000&h=1687)

<!-- 

For unconventional art archives such as artist's books, the network model of linked data provides a means of mapping relationships between indefinable embodied versions, constructing complex histories beyond categorisation or canonisation.

However, community discussions revealed difficulty in fully describing the array of relationships across editions, reinterpretations, serializations, or appropriations of publications within the model structure.

Rossenova & Di Franco (2022)

 -->
 

---

![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## Interlinking Data on the Web

- The Web
- The Semantic Web
- Linked Open Data

<!-- 
I am going to deep dive a little bit more about how data, as the example from the previous two slides, can be interlinked on the web, I will try not be too technical. 

 -->

---

<!-- footer: Interlinking Data on the Web -->


# An Open Vision of the Web

> The [World Wide Web] project merges the techniques of information retrieval and hypertext to make an easy but powerful global information system. The project started with **the philosophy that much academic information should be freely available to anyone**.

[Berners-Lee 1991]

<!-- 
The first thing I want to highlight is that the web was openly created, in 1989 at CERN by Tim Berners-Lee.

 -->


---

# The Semantic Web or _the Web of Data_

The Semantic Web is an extension of the World Wide Web, through standards, to make it machine-readable.

![center width:530px](https://julsraemy.ch/prezi/assets/tweaked-semweb-layer-cake.webp)

Tweaked Semantic Web Layer Cake [Idehen 2017]

<!-- This Web, which has claimed to be a Semantic Web for several years now, has a centrepiece known as Resource Description Framework (RDF), a general method for describing and exchanging graph data. The Semantic Web offers major opportunities for scholarship as it allows data to be reasoned together, that is to be understood by machines via those RDF-based ontologies, a formal way to represent human-like knowledge.  -->

---

# Linked Open Data (LOD)

![center](https://5stardata.info/images/5-star-steps.png)

5-star deployment scheme for Open Data: https://5stardata.info/

<!-- 

In 2010, Tim Berners-Lee introduced the Five-Star Open Data Deployment Scheme to provide a structured framework for publishing and promoting data on the web. 

5-star open data scheme 
1) make your stuff available on the Web (whatever format) under an open license
2) make it available as structured data
3) make it available in a non-proprietary open format (e.g., CSV instead of Excel
4) use URIs to denote things, so that people can point at your stuff
5) link your data to other data to provide context -->

---

# CAS as Linked Open Data

## High-level overview of the CAS Data Model


![center](https://julsraemy.ch/prezi/assets/cas-data-model-overview.svg)

<!-- 
Example of the updated data model, their classes or entities if you will and how they are connected to each other through properties, that are actually metadata fields. 

 -->

---

# CAS as Linked Open Data

## Overview of the dataset on DSP-APP

![center w:715](https://julsraemy.ch/prezi/assets/dsp_cas.png)

https://app.dasch.swiss/project/Wacpqk4-SfujXYw5EeUoCw

<!-- 
You can see here the same entities on the DaSCH Service Platform application and the number of resources that exist for each of these. 

 -->


---

# CAS as Linked Open Data

## Ontology Entry Point on DSP-API

![center w:870](https://julsraemy.ch/prezi/assets/dsp_cas_json.png)

https://api.dasch.swiss/ontology/0812/ekws/v2

<!-- 
Technically, this is how the data model looks like through the application programming interface or API, in a format called JSON-LD.

 -->


---

# Cropped image of SGV_10P_00026

![center w:315](https://iiif.dasch.swiss/0812/35kmGvN0wAY-sOh6QKN0xsX.jpx/138,98,2756,3704/max/0/default.jpg)

https://iiif.dasch.swiss/0812/35kmGvN0wAY-sOh6QKN0xsX.jpx/138,98,2756,3704/1000,/0/default.jpg

<!-- 

The DaSCH Service Platform has also implemented another API, which is the IIIF Image API - and I am going to talk more about this afterwards. Here is the URL you that provides you a cropped image.

SGV_10P_00026
[Haus Kreis am Steinengraben 79 in Basel]

 -->


---

# SGV_10P_00026 on DSP-APP

![center w:970](https://julsraemy.ch/prezi/assets/dsp_cas_SGV_10P_SGV_10P_00026.png)


https://app.dasch.swiss/search/fulltext/SGV_10P_00026

<!-- 

`Object` and `ImageRepresentation`

 -->


---

# SGV_10P_00026 on PIA Omeka-S UI and API

![bg 97%](https://julsraemy.ch/prezi/assets/pia_omeka_s_SGV_10P_00026_ui.png) ![bg 73%](https://julsraemy.ch/prezi/assets/pia_omeka_s_SGV_10P_00026_json.png)

<!-- 
Another view of the same resource but on our prototype which also comes with its own API, here it's not the representation of the all model but the representation of this particular resource through the API.

 -->

---



# A Linked Constellation

![](https://julsraemy.ch/prezi/assets/infrastructure_constellation.svg)

<!-- 

Lots of different entry points you may ask...

Synoptic View of the PIA Infrastructure: Showcasing its Connection to DSP and the CAS Photo Archive Website

How to ensure that this linked constellation remains universally usable by developers that create tools, services, and interfaces? How to make things easier for PIA in terms of external collaboration? What I mean by this is that not everything needs to happen on our front-end...

 -->

---

![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## Linked Open Usable Data (LOUD)

- Design Principles
- Standards for (Semantic) Interoperability
- Social Fabrics of IIIF and Linked Art
- LUX, Yale Collections Discovery

<!-- 
This is the basis of my answer: Linked Open Usable Data, not ony linked, not only open, but usable data. I will talk about it design principles, the different standards, then discuss their social fabrics that develop and maintain such standards as well as briefly showcasing a platform that embodies the implementation of such community-driven standards on a large scale.

 -->

---

<!-- footer: Linked Open Usable Data -->

# Linked Open Usable Data (LOUD)

## LOUD


- The term was coined by Robert Sanderson [2018, 2019] who has been involved in the conception and maintenance of web standards, mainly in the cultural heritage field.

- LOUD's goal is to achieve the Semantic Web's intent on a global scale in a usable fashion by leveraging community-driven standards (e.g. IIIF, Linked Art).

- It has five main design principles to make the data more easily accessible to software developers, who play a key role in interacting with the data and building software and services on top of it, and to some extent to academics. 

---

![bg opacity:.2](https://iiif.dasch.swiss/0812/3Z1k2I7LDap-Ww23UPF4EXk.jpx/full/max/0/default.jpg)

## Design Principles

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->


---

![bg opacity:.14](https://iiif.dasch.swiss/0812/276uIbjSulF-k5RrtYZ3LUA.jpx/full/max/0/default.jpg)

# LOUD Design Principles

## Five design principles

- The right Abstraction for the audience
- Few Barriers to entry
- Comprehensible by introspection
- Documentation with working examples
- Few Exceptions, instead many consistent patterns

https://linked.art/loud/


<!-- The overall idea of LOUD is to make data easy to use for humans, especially for developers. JSON-LD allows for some mapping of ontological constructs into JSON, which is the lingua-franca of modern developers and is a cornerstone technology of LOUD. Five design principles to promote data consumption have been conceived. 
To be part of the Web, not just on the Web.  -->

---

![bg center width:45% opacity:0.07](https://json-ld.org/images/json-ld-logo.png)  

# LOUD Standards

## Specifications that follow the LOUD principles

- International Image Interoperability Framework (IIIF)
- _W3C Web Annotation Data Model_
- Linked Art

---

![bg opacity:.2](https://iiif.dasch.swiss/0812/3Z1k2I7LDap-Ww23UPF4EXk.jpx/full/max/0/default.jpg)

## Standards for (Semantic) Interoperability

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->


---


![bg opacity:.3](https://www.artic.edu/iiif/2/a6b1cdb3-accf-a52f-78df-cb39de3be5c6/full/843,/0/default.jpg)
![bg opacity:.3](https://www.artic.edu/iiif/2/400aafd7-392c-cd87-b8b4-0ff2faedf967/full/843,/0/default.jpg)
![bg opacity:.3](https://www.artic.edu/iiif/2/1542469c-b658-6e13-5701-dad656f51733/full/843,/0/default.jpg)

## <!-- fit --> Images are fundamental carriers of information

<!-- So why do we need IIIF? Digital images are fundamental carriers of information across the fields of cultural heritage, STEM, and others. They help us understand complex processes through visualization. They grab our attention and help us quickly understand abstract concepts. They help document many the past--and the  present--and preserve it for the future. They are also ubiquitous: we interact with thousands of them every day both in real life and on the web. In short, images are important and we interact with large volumes of them online. 

Image 1: Female Figurine, Chupicuaro, 500/300 B.C
Image 2: Vision of Saint Gregory, unknown artist, n.d.
Image 3: Iyo Province: Saijo, Utagawa Hiroshige, 1855
-->

---

![bg contain opacity:.28](https://julsraemy.ch/prezi/assets/silos.png)

# The Problem

# A world of silos and duplication

Image delivery on the Web has historically been hard, slow, expensive, disjointed, and locked-up in silos.

---

# The Problem


![bg contain](https://julsraemy.ch/prezi/assets/silos-repos.png)


---

# The Solution

![center bg width:45%](https://julsraemy.ch/prezi/assets/IIIF-logo-500w.png)

---

# Deep Zoom with Large Images

![center w:800](https://julsraemy.ch/prezi/assets/iiif_deepzoom.gif)

https://purl.stanford.edu/hs631zg4177

---

# Compare Images

![center](https://julsraemy.ch/prezi/assets/compare.gif)

Letter from Alexander Hamilton Papers (September 6, 1780), Library of Congress: https://prtd.app/#72f604db-6869-4c08-91ce-7c79502a7f35

---


# Reunify

![center w:600](https://julsraemy.ch/prezi/assets/biblissima-demo.gif)

https://demos.biblissima.fr/chateauroux/demo/


---

# Search within

![center](https://julsraemy.ch/prezi/assets/content-search.gif)

Franks, Kendal; Royal College of Surgeons of England. _The Germ Theory_. via Wellcome Library.


---

# Storytelling

![center](https://julsraemy.ch/prezi/assets/storiiies.gif)

Storiiies: https://www.cogapp.com/r-d/storiiies


---

# Layers of digitisation

![center width:680px](https://julsraemy.ch/prezi/assets/Leiden_curtain_viewer.gif)


Leiden Collection's Curtain Viewer: 
https://www.theleidencollection.com/viewer/david-and-uriah/

---

# Crowdsource

![center](https://julsraemy.ch/prezi/assets/crowdsourcing-nlw.gif)

Crowdsourcing initiative from the National Library of Wales

---

# Beyond images

![center w:700](https://iiif.io/assets/uploads/ddmal_section.gif)

IIIF AV Player Demo from McGill University: https://ddmal.music.mcgill.ca/IIIF-AV-player/


---

# IIIF Ecosystem

![center](https://julsraemy.ch/assets/images/silos_to_iiif.gif)


---

# IIIF Specifications

- **Image API**
- **Presentation API**
- Authorization Flow API
- Change Discovery API
- Content Search API
- Content State API

_The Image and Presentation application programming interfaces (APIs) are referred to as the core IIIF APIs._

https://iiif.io/api

<!-- 
A series of APIs for different purposes...

 -->

---

# Web Annotation Data Model 

![center](https://julsraemy.ch/prezi/assets/anno-model.png)

https://www.w3.org/TR/annotation-model/

---

# Machine-generated annotations in a IIIF setting

## Example from the PIA research project

![center width:700px](https://julsraemy.ch/prezi/assets/pia_iiif_mirador.png)

See Cornut et al. [2023]

---

# Machine-generated annotations in a IIIF setting

```json
{
  "@context": "http://iiif.io/api/presentation/3/context.json",
  "id": "https://iiif.participatory-archives.ch/annotations/SGV_12N_19783-p1-list.json",
  "type": "AnnotationPage",
  "items": [
    {
      "@context": "http://www.w3.org/ns/anno.jsonld",
      "id": "https://iiif.participatory-archives.ch/annotations/SGV_12N_19783-p1-list/annotation-385261.json",
      "motivation": "commenting",
      "type": "Annotation",
      "body": [
        {
          "type": "TextualBody",
          "value": "person",
          "purpose": "commenting"
        },
        {
          "type": "TextualBody",
          "value": "Object Detection (vitrivr)",
          "purpose": "tagging"
        },
        {
          "type": "TextualBody",
          "value": "<br><small>Detection score: 0.9997</small>",
          "purpose": "commenting"
        }
      ],
      "target": {
        "source": "https://iiif.participatory-archives.ch/SGV_12N_19783/canvas/p1",
        "selector": {
          "type": "FragmentSelector",
          "conformsTo": "http://www.w3.org/TR/media-frags/",
          "value": "xywh=2091,1119,1113,3413"
        },
        "dcterms:isPartOf": {
          "type": "Manifest",
          "id": "https://iiif.participatory-archives.ch/SGV_12N_19783/manifest.json"
        }
      }
    },
```

---

![center bg width:45%](https://julsraemy.ch/prezi/assets/Linked_Art_logo.png)

# Cross-institutional interoperability without semantic?

Here enters...


---


# Intent of Linked Art: finding the right balance

![center width:800px](https://julsraemy.ch/prezi/assets/la_usability_completeness.png)

[Sanderson 2023]

<!-- 

- Linked Art is focused on usability, not full precision / completeness
- Consistently solves actual challenges from real data
- Development is iterative, as new use cases are found

 -->

---

# Linked Art Data Model

![center](https://julsraemy.ch/prezi/assets/la-overview.svg)

<!-- 
Linked Art presents a layered framework that distinguishes between the conceptual and implementation aspects of its model. This diagram illustrates five layers, delineating the transition from shared abstractions (in blue) to their sustainable implementations (in green) in the Linked Art ecosystem.

 -->

---

# Linked Art from 50k feet

![center](https://julsraemy.ch/prezi/assets/linkedart_50k_feet.svg)

[Raemy et al. 2023, adapted from Sanderson 2018]

---

# Linked Art – Digital Object

![bg opacity:.85](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

```json
{
  "@context": "https://linked.art/ns/v1/linked-art.json", 
  "id": "https://data.participatory-archives.ch/digital/42.json",
  "type": "DigitalObject",
  "_label": "[Katze auf einer Mauer]",
  "classified_as": [
    {
      "id": "http://vocab.getty.edu/aat/300215302", 
      "type": "Type", 
      "_label": "Digital Image"
    }
  ],

```


---



# Linked Art Digital Integration (with IIIF)

![center](https://julsraemy.ch/prezi/assets/IIIF-LA.svg)


---


# LOUD Standards

### IIIF

* IIIF facilitates the sharing of high-resolution image-based content through a series of specifications. It also makes use of some resource types defined by the Web Annotation Data Model. Semantic metadata can be linked from IIIF resources via `seeAlso`.

### Web Annotation Data Model

* The Web Annotation Data Model provides a standard for creating and sharing annotations across various platforms.

###  Linked Art

* Linked Art provides a model and an API for semantically describing cultural heritage. With this specification, it is possible as well to describe web services such as IIIF.

<!-- 

LOUX integrates technologies, mostly community-driven, like IIIF, WADM, and Linked Art. Together, they demonstrate a transformative potential in how cultural heritage data is interacted with and understood, reshaping traditional humanities and opening new research opportunities.

 -->


---



![bg opacity:.2](https://iiif.dasch.swiss/0812/3Z1k2I7LDap-Ww23UPF4EXk.jpx/full/max/0/default.jpg)

## Social Fabrics of IIIF and Linked Art

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->


---


![center bg width:50% opacity:.1](https://julsraemy.ch/prezi/assets/IIIF-logo-500w.png)

# International Image Interoperability Framework (IIIF) 

## IIIF

- A model for presenting and annotating content
- A global community that develops shared application programming interfaces (APIs), implements them in software, and exposes interoperable content

https://iiif.io


<!-- IIIF is a community-driven initiative, which brings together key players in the academic and CH fields, and has defined open and shared APIs to standardise the way in which image-based resources are delivered on the Web. Implementing the IIIF APIs enables institutions to make better use of their digitised or born-digital material by providing, for instance, deep zooming, comparison, full-text search of OCR objects or annotation capabilities.  -->


---

# A global community...

## ...but mostly from the Northern hemisphere

![center w:700](https://julsraemy.ch/prezi/assets/iiif-map.png)

https://bit.ly/iiifmap

---

# IIIF Community

- **State and National Libraries**: Bavarian State Library, French National Library (BnF), British Library, National Library of Estonia, New York Public Library, Vatican Library, etc.

- **Archives**: Blavatnik Foundation Archive, Indigenous Digital Archive, Internet Archive, Swedish National Archives, Swiss Federal Archives, etc.

- **Museums & Galleries**: Art Institute Chicago, J. Paul Getty Trust, Smithsonian, Victoria & Albert Museum, MIT Museum, National Gallery of Art, Van Gogh Worldwide, etc.

- **Universities & Research Institutions**: Cambridge, Cornell University, Ghent University, Swiss National Data and Service Center for the Humanities (DaSCH), Kyoto University, Oxford, Stanford, University of Toronto, Yale University, etc.

- **Aggregators/Facilitators**: Europeana, Cuba-IIIF, Cultural Japan, OCLC ContentDM, etc.

<!-- 

Organisations

 -->

---

# IIIF Community

![center w:1050](https://iiif.io/assets/images/heroes/event_2.webp)

2019 IIIF Conference, Göttingen, Germany

<!-- 

And individuals/meetings

 -->

---


# IIIF Community Practices

![bg 85%](https://julsraemy.ch/prezi/assets/iiif-trc-1.png)
![bg 95%](https://julsraemy.ch/prezi/assets/iiif-trc-2.png)

---

# IIIF Community Practices

![center bg 65%](https://julsraemy.ch/prezi/assets/use_cases-specifications-1.svg)

---

# IIIF Community Practices

![center bg 65%](https://julsraemy.ch/prezi/assets/use_cases-specifications-2.svg)

---

![center bg width:45% opacity:.06](https://julsraemy.ch/prezi/assets/Linked_Art_logo.png)

# Linked Art

Linked Art is a community and a CIDOC (_ICOM International Committee for Documentation_) Working Group collaborating to define a metadata application profile for describing cultural heritage, and the technical means for conveniently interacting with it.

https://linked.art

Some institutions: _The American Numismatics Society, Europeana, The Frick Collection, J. Paul Getty Trust, The Metropolitan Museum of Art, The Museum of Modern Art, National Gallery of Art (US), Rijksmuseum, Victoria and Albert Museum, Yale Center for British Art_

---

# Linked Art Community Practices

![center w:450](https://julsraemy.ch/prezi/assets/linked-art-call.png)

https://groups.google.com/g/linked-art/c/8DcbDIExdS8/m/RTRQtOBsFQAJ

---

# Linked Art Community Call

![bg 61%](https://julsraemy.ch/prezi/assets/attendance_stacked_bar_la.svg)

<!-- 

This bar plot provides a snapshot of the Linked Art meetings from January 2019 to March 2024. The group convenes fortnightly to deliberate on refining the model and the API. It indicates participation trends over this period, showing that 130 different individuals attended the 115 meetings held, predominantly in a virtual format, with five of these meetings being face-to-face. Each participant attended an average of 13.57 of sessions, but the median attendance was only 2, indicating a very long tail of participation. This suggests a core group of highly engaged members who contribute consistently, while a larger number of participants engage more sporadically.

 -->

---



![bg opacity:.1](https://iiif.dasch.swiss/0812/276uIbjSulF-k5RrtYZ3LUA.jpx/full/max/0/default.jpg)

# LOUD-driven Communities

## IIIF and Linked Art: social fabrics of sound socio-technical practices

- Synergy of effective social and technical integration with an emphasis on usability
- Unified by shared expertise and leadership
- Collaboration beyond technical boundaries
- Inclusivity and diversity in participation
- Openness and friendliness as core values
- Commitment to transparency
- Organisation of online and face-to-face meetings

[Raemy 2023]

<!-- 
Socio-technical aspects

Emphasis on Usable Linked Data: Both IIIF (International Image Interoperability Framework) and Linked Art communities prioritize creating and using data that is interconnected, user-friendly, and easily accessible.

Shared Leadership and Expertise: Key individuals play pivotal roles across both initiatives, bringing a wealth of shared knowledge and leadership.

Joint Standards and Development Efforts: Collaboration is a cornerstone in these communities, evident in their joint efforts in standardizing, developing, and organizing meetings. This fosters a strong culture of community-led initiatives and collective wisdom.

Inclusivity and Collaboration at Core: Both communities are known for their inclusive approach, welcoming contributions and ideas from diverse backgrounds and expertise.

Openness and Friendliness as Guiding Principles: A welcoming atmosphere and an open-door policy characterize both IIIF and Linked Art, encouraging participation and innovation.

Commitment to Transparency: Transparency is key in all their operations, from decision-making to development processes, ensuring that all actions are clear and accountable to the community.

 -->

 ---



![bg opacity:.2](https://iiif.dasch.swiss/0812/3Z1k2I7LDap-Ww23UPF4EXk.jpx/full/max/0/default.jpg)

## LUX, Yale Collections Discovery 

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->


---

# LUX 

![bg opacity:.16](https://library.yale.edu/sites/default/files/beinecke720.jpeg)
![bg opacity:.16](https://britishart.yale.edu/sites/default/files/img/overview/2020-06/2016EF11.572_D8.jpg)
![bg opacity:.16](https://th-thumbnailer.cdn-si-edu.com/DZU5wD7JlgYEjvqC0RGXWZ_45EM=/1000x750/filters:no_upscale()/https://tf-cmsv2-smithsonianmag-media.s3.amazonaws.com/filer/fa/49/fa494e15-0d54-403d-9c50-3af1c5890780/ypmarexhgreathall001web.jpg)
![bg opacity:.16](https://artgallery.yale.edu/sites/default/files/styles/max_2600x2600/public/2023-03/2023-ag-exb-4581-0003-pub.jpg)

LUX provides a unified gateway built on open standards to more than 41 million cultural heritage resources held by Yale's museums, archives and libraries: 

- Yale University Library
- Yale Center for British Art
- Yale Peabody Museum
- Yale University Art Gallery.

LUX: https://lux.collections.yale.edu/

[Metcalfe Hurst 2023; Raemy & Sanderson 2023]

Data Transformation Pipeline Code: https://github.com/project-lux/data-pipeline

<!-- 

 LUX enhances and prepares Yale collections data for further collaboration,  use, and re-use. With the support of a well-resourced research university–including Yale’s Vice-Provost office–in addition to the support of active committees with members across Yale and a meticulous technical team, LUX is well-positioned to help bridge gaps and create more accessible and diverse representations of cultural heritage collections.  

 [Metcalfe Hurst 2023]

 -->

---


# LUX

![center](https://julsraemy.ch/prezi/assets/lux-demo.gif)

[Link to optimised video resolution](https://julsraemy.ch/prezi/assets/lux-demo.webm)



---

![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## Conclusion


---

<!-- footer: Conclusion -->

# Infrastructure [Star 1999]

> People commonly envision infrastructure as a system of substrates – railroad, lines, pipes and plumbing, electrical power plants, and wires. **It is by definition invisible, part of the background for other kinds of work**. It is ready-to-hand. This image holds up well enough for many purposes – turn on the faucet for a drink of water and you use a vast infrastructure of plumbing and water regulation without usually thinking much about it.

## Dimensions

Embeddedness, transparency, reach or scope, learned as part of membership, links with conventions of practice, embodiment of standards, built on an installed base, becomes visible upon breakdown, is fixed in modular increments, not all at once globally

<!-- 

Thee of the nine dimensions...

Embeddedness: Infrastructure is sunk into and inside of other structures, social arrangements, and technologies. People do not necessarily distinguish the several coordinated aspects of infrastructure.

Links with conventions of practice: Infrastructure both shapes and is shaped by the conventions of a community of practice.

Embodiment of standards: Modified by scope and often by conflicting conventions, infrastructure takes on transparency by plugging into other infrastructures and tools in a standardised fashion.


 -->


---


# LOUD-Driven Infrastructure

![center w:1000](https://julsraemy.ch/prezi/assets/loud-infra-example.jpg)

[Felsing et al. 2023]


---

# Conclusion

## LOUD in a nutshell

* Grassroots development of IIIF and Linked Art with collaboration and transparency are one of the key factors, but implementations are needed to be conducted in parallel (specifications versus demonstrability).

* LOUD standards, when used in conjunction, enhances semantic interoperability, even if it comes at the cost of ontological purity.

* LOUD practices and standards should serve as common denominators for cultural heritage institutions, public bodies as well as research projects.

<!-- 

An important proposition arises from the observation that adherence to the \ac{LOUD} design principles makes specifications more likely to be adopted. The primary benefit of adopting \ac{LOUD} standards lies in their grassroots nature. The development and maintenance of \ac{LOUD} standards by dedicated communities are characterised by collaboration, consensus building, and transparency. This grassroots approach not only aligns with the core values of openness and collaboration within the \ac{DH} community but also serves as a common denominator between \ac{DH} practitioners and \acp{CHI}. This unique alignment fosters a sense of shared purpose and common ground. However, it's essential to acknowledge that while \ac{LOUD} and its associated standards, including IIIF, hold immense promise, their limited recognition in the wider socio-technical ecosystem may currently hinder their full potential impact.

-->

---

# Conclusion

## LOUD within PIA


* Leveraging software developed by the wider IIIF community, alongside adopting best practices from Linked Art.

* Benefiting from cross-interoperability capabilities.

* Engaging public contributions and enriching narratives through crowdsourcing and storytelling approaches.

* Creating opportunities to meet and collaborate.

<!-- 

Taking part of the community (directly or indirectly)

 -->



---

![bg opacity:.14](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)

<!-- _backgroundColor: #465B64  -->
<!-- _color: white  -->
<!-- _header: " "  -->
<!-- _footer: " "  -->

## Discussion

---

<!-- footer: Discussion -->

# Discussion

## Interlinking Cultural Heritage Data with Community-driven Principles and Standards

- Can LOUD practices and standards serve as unifying elements across diverse cultural heritage data? What are their limitations?

- What strategies should be essential for developing a common data space in the cultural heritage field?

- How does the technical complexity of these integrations affect the required expertise?

- In terms of digital temporality, how can we balance qualitative insights with quantitative data to enrich our understanding of cultural heritage?


---

<!-- footer: References and Image Credits -->

<!-- class: tinytext --> 

# References $I$

Berners-Lee, T. (1991, August 6). WorldWideWeb—Executive summary. Archive.Md. https://archive.md/Lfopj

Cornut, M., Raemy, J. A., & Spiess, F. (2023). Annotations as Knowledge Practices in Image Archives: Application of Linked Open Usable Data and Machine Learning. Journal on Computing and Cultural Heritage, 16(4), 1–19. https://doi.org/10.1145/3625301

Felsing, U., Fornaro, P., Frischknecht, M., & Raemy, J. A. (2023). Community and Interoperability at the Core of Sustaining Image Archives. Digital Humanities in the Nordic and Baltic Countries Publications, 5(1), 40–54. https://doi.org/10.5617/dhnbpub.10649

Idehen, K. U. (2017, July 24). Semantic Web Layer Cake Tweak, Explained. OpenLink Software Blog. https://medium.com/openlink-software-blog/semantic-web-layer-cake-tweak-explained-6ba5c6ac3fab

Metcalfe Hurst, E. (2023). LUX: Yale Collections Discovery. ARLIS/NA Multimedia & Technology Reviews, 2023(4), 1–4. https://doi.org/10.17613/3hy1-pv45

Mr Gee. (2023, October 12). Day 2 Closing – A multitude of tools. EuropeanaTech 2023. EuropeanaTech 2023, The Hague, Netherlands. https://youtu.be/pOX9CrvAG7I

Raemy, J. A. (2023). Characterising the IIIF and Linked Art Communities: Survey report (p. 29) [Report]. University of Basel. https://doi.org/10.5451/unibas-ep95340

Raemy, J. A., Gray, T., Collinson, A., & Page, K. R. (2023, July 12). Enabling Participatory Data Perspectives for Image Archives through a Linked Art Workflow (Poster). Digital Humanities 2023 Posters. Digital Humanities 2023, Graz, Austria. https://doi.org/10.5281/zenodo.7878358

---

# References $II$

Raemy, J. A., & Sanderson, R. (2023). Analysis of the Usability of Automatically Enriched Cultural Heritage Data (arXiv:2309.16635). arXiv. https://doi.org/10.48550/arXiv.2309.16635

Rossenova, L., & Di Franco, K. (2022). Iterative Pasts and Linked Futures: A Feminist Approach to Modeling Data in Archives and Collections of Artists’ Publishing. Perspectives on Data. https://doi.org/10.53269/9780865593152/05

Sanderson, R. (2018, May 15). Shout it Out: LOUD. EuropeanaTech Conference 2018, Rotterdam, the Netherlands. https://www.slideshare.net/Europeana/shout-it-out-loud-by-rob-sanderson-europeanatech-conference-2018

Sanderson, R. (2019). Keynote: Standards and Communities: Connected People, Consistent Data, Usable Applications. 2019 ACM/IEEE Joint Conference on Digital Libraries (JCDL), 28. https://doi.org/10.1109/JCDL.2019.00009

Sanderson, R. (2023, October 13). Understanding Linked Art. Linked Art face-to-face meeting, Amsterdam, The Netherlands. https://www.slideshare.net/azaroth42/understanding-linked-art

Star, S. L. (1999). The Ethnography of Infrastructure. American Behavioral Scientist, 43(3), 377–391. https://doi.org/10.1177/00027649921955326

UNESCO. Culture for Development Indicators. (2014). Methodology Manual. United Nations Educational, Scientific and Cultural Organization. https://n2t.net/ark:/48223/pf0000229608


---

![bg opacity:.2](https://iiif.dasch.swiss/0812/3GiQt3LMMgl-ToSOskchDW7.jpx/full/max/0/default.jpg)
![bg opacity:.2](https://iiif.dasch.swiss/0812/5fZk9n63llU-v6bWewMrtCz.jpx/full/max/0/default.jpg)
![bg opacity:.2](https://iiif.dasch.swiss/0812/276uIbjSulF-k5RrtYZ3LUA.jpx/full/max/0/default.jpg)
![bg opacity:.2](https://iiif.dasch.swiss/0812/3Z1k2I7LDap-Ww23UPF4EXk.jpx/full/max/0/default.jpg)

# Image Credits

## Cultural Anthropology Switzerland (CAS)

These images are part of the [photographic archives of Cultural Anthropology Switzerland](https://www.ekws.ch/de/archiv), formerly the _Swiss Society for Folklore Studies_, based in Basel, Switzerland. Licence: CC BY-NC 4.0 [![w:60](https://julsraemy.ch/prezi/assets/cc-by-nc.svg)](https://creativecommons.org/licenses/by-nc/4.0/)

- Brunner, Ernst. [Blick auf das Spalentor]. Basel, 1938. Black and White Negative, 6x6cm. SGV_12 Ernst Brunner. SGV_12N_00115. Alte Bildnummer: AB 15. https://ark.dasch.swiss/ark:/72163/1/0812/6mo320CeXUqvWftaKoKPWws

- Brunner, Ernst. [Katze auf einer Mauer]. Ort und Datum unbekannt. Black and White Negative, 6x6cm. SGV_12 Ernst Brunner. SGV_12N_19553. Alte Bildnummer: HV 53. https://ark.dasch.swiss/ark:/72163/1/0812/9Uux7KkDW92sHVgDliEHbwV

- Brunner, Ernst. [Ringtanz während der Masüras auf der Alp Sura]. Guarda, 1939. Black and White Negative, 6x6cm. SGV_12 Ernst Brunner. SGV_12N_08589. Alte Bildnummer: DL 89. https://ark.dasch.swiss/ark:/72163/1/0812/T6ITgGbkVomteyknedSDsA7

- Brunner, Ernst. Luzerner Studenten studieren das Luzerner Bauernhaus. Kanton Luzern, August 1958. Black and White Negative, 6x6cm. SGV_12 Ernst Brunner. SGV_12N_44825. Alter Bildnummer:  SY 25. https://ark.dasch.swiss/ark:/72163/1/0812/B9YPMjRFXIibPQtJ=O=fvAO