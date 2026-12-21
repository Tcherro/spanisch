#!/usr/bin/env python3
"""Grammatik-Themen und Übungen (Stand Lesson 45). Erzeugt data/grammar.json.

Übungstypen:
  mc    – Lücke mit Auswahl. opts[0] ist richtig (die App mischt).
  type  – Eingabe. ans = Liste akzeptierter Antworten.
  order – Satz aus Wörtern bauen. ans = Zielsatz.
Neue Themen/Übungen beim Wochenlauf einfach unten anhängen.
"""
import json
from pathlib import Path

T = []


def topic(id, title, lessons, rule, items):
    T.append({"id": id, "title": title, "lessons": lessons, "rule": rule, "items": items})


def mc(q, de, opts, ex=""):
    return {"t": "mc", "q": q, "de": de, "opts": opts, "ex": ex}


def ty(q, de, ans, ex=""):
    return {"t": "type", "q": q, "de": de, "ans": ans if isinstance(ans, list) else [ans], "ex": ex}


def od(de, ans, ex=""):
    return {"t": "order", "de": de, "ans": ans, "ex": ex}


topic("art", "Artikel & Plural", [1, 2],
      "<p><b>el</b> / <b>los</b> (m.), <b>la</b> / <b>las</b> (f.) – unbestimmt: <b>un, una, unos, unas</b>.</p>"
      "<p>Plural: Vokal + <b>-s</b> (la mesa → las mesas), Konsonant + <b>-es</b> (el tren → los trenes, el autobús → los autobuses).</p>"
      "<p>Achtung: <b>el problema, el idioma, el día, el mapa</b> sind maskulin; <b>la mano, la radio</b> feminin.</p>",
      [
          mc("___ mesa", "der Tisch", ["la", "el", "los", "las"], "mesa endet auf -a → feminin."),
          mc("___ trenes", "die Züge", ["los", "las", "el", "unos"], "Plural maskulin."),
          mc("___ problema", "das Problem", ["el", "la", "los", "una"], "problema ist maskulin, obwohl es auf -a endet."),
          mc("___ idioma es difícil.", "Die Sprache ist schwierig.", ["El", "La", "Los", "Una"], "idioma ist maskulin."),
          mc("Hay ___ farmacia cerca.", "Es gibt eine Apotheke in der Nähe.", ["una", "un", "la", "unas"], "Nach hay steht meist der unbestimmte Artikel."),
          ty("el hotel → los ___", "die Hotels", ["hoteles"], "Konsonant + -es."),
          ty("el autobús → los ___", "die Busse", ["autobuses"], "Konsonant + -es, der Akzent fällt weg."),
          ty("la ciudad → las ___", "die Städte", ["ciudades"], "Konsonant + -es."),
          ty("el niño guapo → los niños ___", "die hübschen Kinder", ["guapos"], "Adjektiv geht mit in den Plural."),
          mc("___ día", "der Tag", ["el", "la", "los", "una"], "día ist maskulin."),
      ])

topic("ser", "Verb ser", [2, 5],
      "<p><b>soy, eres, es, somos, sois, son</b></p>"
      "<p>ser für <b>Identität</b> (Soy Christian), <b>Herkunft/Nationalität</b> (Soy de Alemania, soy alemán), <b>Beruf</b> (Es periodista), "
      "<b>Beschreibung/Charakter</b> (Es alto y simpático), <b>Material</b> (La mesa es de madera), Uhrzeit (Son las tres).</p>",
      [
          mc("Vosotros ___ alemanes, ¿verdad?", "Ihr seid Deutsche, oder?", ["sois", "son", "somos", "estáis"]),
          mc("Nosotros ___ ingleses.", "Wir sind Engländer.", ["somos", "son", "estamos", "sois"]),
          mc("¿Usted ___ el Director General?", "Sind Sie der Generaldirektor?", ["es", "eres", "está", "son"], "usted wird wie 3. Person konjugiert."),
          mc("¿Y tú de dónde ___?", "Und woher kommst du?", ["eres", "es", "estás", "soy"]),
          mc("Mallorca ___ una isla preciosa.", "Mallorca ist eine wunderschöne Insel.", ["es", "está", "hay", "son"]),
          mc("La mesa ___ de madera.", "Der Tisch ist aus Holz.", ["es", "está", "tiene", "son"], "Material → ser."),
          mc("Mi novio ___ periodista y yo ___ economista.", "Mein Freund ist Journalist und ich Ökonomin.", ["es / soy", "está / estoy", "es / es", "son / soy"]),
          ty("Ella ___ de Valencia.", "Sie ist aus Valencia.", ["es"]),
          ty("Todos mis alumnos ___ alemanes.", "Alle meine Schüler sind Deutsche.", ["son"]),
          od("Ich bin aus Deutschland.", "Soy de Alemania."),
          od("Mein Lehrer ist dünn und groß.", "Mi profesor es delgado y alto."),
      ])

topic("estar", "Verb estar", [6, 7],
      "<p><b>estoy, estás, está, estamos, estáis, están</b></p>"
      "<p>estar für <b>Ort/Position</b> (estar en: Estoy en Palma), <b>Laune</b> (Hoy estoy contento), <b>Gesundheit</b> (Está resfriado), "
      "<b>Familienstand</b> (Estamos casados) und <b>Zustand</b> (La tienda está cerrada).</p>",
      [
          mc("Hoy ___ muy contento.", "Heute bin ich sehr froh.", ["estoy", "soy", "está", "tengo"], "Laune → estar."),
          mc("Mi hermano ___ resfriado.", "Mein Bruder ist erkältet.", ["está", "es", "tiene", "hay"], "Gesundheit → estar."),
          mc("Nosotros ___ casados.", "Wir sind verheiratet.", ["estamos", "somos", "están", "tenemos"], "Familienstand → estar (Isa, L6)."),
          mc("Las tiendas ___ cerradas.", "Die Läden sind geschlossen.", ["están", "son", "hay", "está"]),
          mc("¿Dónde ___ los pasajeros?", "Wo sind die Passagiere?", ["están", "son", "hay", "estáis"]),
          mc("Mi marido ___ en Alemania.", "Mein Mann ist in Deutschland.", ["está", "es", "hay", "va"]),
          ty("¿Cómo ___ (tú)?", "Wie geht es dir?", ["estás"]),
          ty("(yo) ___ cansado.", "Ich bin müde.", ["estoy"]),
          ty("Vosotros ___ estresados.", "Ihr seid gestresst.", ["estáis", "estais"]),
          od("Die Bücher sind in der Tasche.", "Los libros están en la cartera."),
      ])

topic("serestar", "ser oder estar", [6, 7, 8, 13],
      "<p><b>ser</b> = was/wer etwas ist (Identität, Herkunft, Beruf, Charakter, Material).</p>"
      "<p><b>estar</b> = wo etwas ist und wie es gerade ist (Ort, Laune, Gesundheit, Zustand).</p>"
      "<p>Merksatz aus L6: Estar bei möglicher Statusänderung und bei Ortsangaben.</p>"
      "<p>Achtung: <b>El es de Florida</b> (Herkunft), nicht <i>está de Florida</i>.</p>",
      [
          mc("John ___ de Florida.", "John ist aus Florida.", ["es", "está"], "Herkunft → ser."),
          mc("Él ___ profesor.", "Er ist Lehrer.", ["es", "está"], "Beruf → ser."),
          mc("Mi hermana ___ morena y ___ muy simpática.", "Meine Schwester ist brünett und sehr sympathisch.", ["es / es", "está / está", "es / está", "está / es"]),
          mc("El café ___ frío.", "Der Kaffee ist kalt (geworden).", ["está", "es"], "Momentaner Zustand → estar."),
          mc("Madrid ___ la capital de España.", "Madrid ist die Hauptstadt Spaniens.", ["es", "está"]),
          mc("Madrid ___ en el centro de España.", "Madrid liegt im Zentrum Spaniens.", ["está", "es"], "Lage → estar."),
          mc("Hoy ___ cansada.", "Heute bin ich müde.", ["estoy", "soy"]),
          mc("La plaza de España ___ muy grande y muy famosa.", "Die Plaza de España ist sehr groß und berühmt.", ["es", "está"]),
          mc("¿Qué hora ___?", "Wie spät ist es?", ["es", "está"], "Uhrzeit → ser."),
          mc("La farmacia ___ abierta.", "Die Apotheke ist geöffnet.", ["está", "es"]),
          mc("Mi padre ___ médico pero hoy ___ enfermo.", "Mein Vater ist Arzt, aber heute ist er krank.", ["es / está", "está / es", "es / es", "está / está"]),
      ])

topic("hay", "hay oder estar", [2, 7],
      "<p><b>hay</b> (von haber) = es gibt – für etwas Unbestimmtes: <i>Hay una farmacia cerca.</i> ¿Qué hay en la mesa?</p>"
      "<p><b>estar</b> = befindet sich – für etwas Bestimmtes: <i>La farmacia está en esta calle.</i></p>"
      "<p>hay + un/una/unos/Zahl/mucho/nada; está/están + el/la/mi/Namen.</p>",
      [
          mc("¿___ una farmacia cerca de aquí?", "Gibt es hier in der Nähe eine Apotheke?", ["Hay", "Está", "Es", "Tiene"]),
          mc("La farmacia ___ en esta calle.", "Die Apotheke ist in dieser Straße.", ["está", "hay", "es", "están"]),
          mc("¿Cuántos bancos ___ en esta calle?", "Wie viele Banken gibt es in dieser Straße?", ["hay", "están", "son", "tienen"]),
          mc("¿___ algo en la mesa? – No, no ___ nada.", "Liegt etwas auf dem Tisch? – Nein, nichts.", ["Hay / hay", "Está / está", "Es / es", "Hay / está"]),
          mc("Mis gafas ___ en el coche.", "Meine Brille ist im Auto.", ["están", "hay", "son", "está"]),
          mc("En mi casa ___ cuatro personas.", "In meinem Haus wohnen/sind vier Personen.", ["hay", "están", "son", "es"]),
          ty("¿Cuántas niñas ___ en tu escuela?", "Wie viele Mädchen gibt es in deiner Schule?", ["hay"]),
          od("Wo gibt es eine Apotheke in der Nähe?", "¿Dónde hay una farmacia cerca?"),
      ])

topic("preg", "Fragewörter", [2, 4],
      "<p><b>¿Qué?</b> was · <b>¿Cómo?</b> wie · <b>¿Dónde?</b> wo · <b>¿Adónde?</b> wohin · <b>¿De dónde?</b> woher · "
      "<b>¿Quién/Quiénes?</b> wer · <b>¿Cuál/Cuáles?</b> welche(r) · <b>¿Cuánto/a/os/as?</b> wie viel(e) · <b>¿Cuándo?</b> wann · "
      "<b>¿Por qué?</b> warum – Antwort: <b>porque</b>.</p><p>Fragewörter tragen immer einen Akzent.</p>",
      [
          mc("¿___ eres? – Soy de Alemania.", "Woher kommst du?", ["De dónde", "Dónde", "Adónde", "Cómo"]),
          mc("¿___ vives? – Vivo en Mallorca.", "Wo wohnst du?", ["Dónde", "De dónde", "Adónde", "Cuándo"]),
          mc("¿___ va el tren? – A París.", "Wohin fährt der Zug?", ["Adónde", "Dónde", "De dónde", "Cuál"]),
          mc("¿___ son tus hijos?", "Welche sind deine Kinder?", ["Cuáles", "Cuál", "Quién", "Qué"]),
          mc("¿___ es todo?", "Wie viel macht alles?", ["Cuánto", "Cuántos", "Qué", "Cómo"]),
          mc("¿___ bancos hay?", "Wie viele Banken gibt es?", ["Cuántos", "Cuánto", "Cuántas", "Qué"]),
          mc("¿___ estudias español? – ___ vivo en Mallorca.", "Warum lernst du Spanisch? – Weil ich auf Mallorca lebe.", ["Por qué / Porque", "Porque / Por qué", "Qué / Porque", "Cómo / Por"]),
          mc("¿___ es ese señor?", "Wer ist dieser Herr?", ["Quién", "Quiénes", "Cuál", "Qué"]),
          ty("¿___ te llamas?", "Wie heißt du?", ["Cómo", "cómo", "como"]),
          ty("¿___ hora es?", "Wie spät ist es?", ["Qué", "qué", "que"]),
      ])

topic("reg", "Regelmäßige Verben (Präsens)", [3, 9],
      "<p><b>-ar</b> hablar: hablo, hablas, habla, hablamos, habláis, hablan</p>"
      "<p><b>-er</b> comer: como, comes, come, comemos, coméis, comen</p>"
      "<p><b>-ir</b> vivir: vivo, vives, vive, vivimos, vivís, viven</p>",
      [
          ty("leer – yo ___", "ich lese", ["leo"]),
          ty("leer – vosotros ___", "ihr lest", ["leéis", "leeis"]),
          ty("hablar – nosotros ___", "wir sprechen", ["hablamos"]),
          ty("vivir – ellos ___", "sie wohnen", ["viven"]),
          ty("trabajar – tú ___", "du arbeitest", ["trabajas"]),
          ty("comer – usted ___", "Sie essen", ["come"]),
          ty("escribir – nosotros ___", "wir schreiben", ["escribimos"]),
          ty("estudiar – yo ___", "ich lerne", ["estudio"]),
          mc("Él ___ tres idiomas.", "Er spricht drei Sprachen.", ["habla", "hablo", "hablas", "hablan"]),
          mc("Los estudiantes ___ ya bastante español.", "Die Studenten sprechen schon ziemlich gut Spanisch.", ["hablan", "habla", "hablamos", "habláis"]),
          mc("Esta noche ___ en un restaurante.", "Heute Abend essen wir in einem Restaurant.", ["cenamos", "cenan", "ceno", "cenáis"]),
          od("Mein Bruder lebt im Ausland.", "Mi hermano vive en el extranjero."),
      ])

topic("tener", "tener, tener que, tener ganas", [4, 8, 25, 27],
      "<p><b>tengo, tienes, tiene, tenemos, tenéis, tienen</b></p>"
      "<p><b>tener que</b> + Infinitiv = müssen: <i>Tengo que preparar la comida.</i></p>"
      "<p>Ausdrücke: <b>tener ganas de</b> (Lust haben), <b>tener prisa</b> (es eilig haben), <b>tener fiebre</b>, <b>tener ... años</b>, <b>tener hambre/sed</b>.</p>",
      [
          mc("___ dos hijos: un niño y una niña.", "Wir haben zwei Kinder.", ["Tenemos", "Tienen", "Tengo", "Somos"]),
          mc("___ que leer.", "Ich muss lesen.", ["Tengo", "Tiene", "Hay", "Debo de"]),
          mc("Tengo que estudiar mucho, pero no ___ ganas.", "Ich muss viel lernen, aber ich habe keine Lust.", ["tengo", "tiene", "estoy", "hay"]),
          mc("Lo siento, ___ prisa.", "Tut mir leid, ich habe es eilig.", ["tengo", "estoy", "soy", "hay"]),
          mc("Mi hijo ___ fiebre.", "Mein Sohn hat Fieber.", ["tiene", "está", "es", "tengo"]),
          mc("¿Cuántos años ___ (tú)?", "Wie alt bist du?", ["tienes", "eres", "estás", "tiene"]),
          ty("Nosotros ___ un perro.", "Wir haben einen Hund.", ["tenemos"]),
          ty("Ellos ___ que trabajar mañana.", "Sie müssen morgen arbeiten.", ["tienen"]),
          od("Ich muss das Essen vorbereiten.", "Tengo que preparar la comida."),
          od("Ich habe viel zu tun.", "Tengo mucho que hacer."),
          od("Hast du Lust, ins Kino zu gehen?", "¿Tienes ganas de ir al cine?"),
      ])

topic("pos", "Possessivbegleiter", [5, 18],
      "<p><b>mi/mis</b> mein · <b>tu/tus</b> dein · <b>su/sus</b> sein/ihr/Ihr · <b>nuestro/a/os/as</b> unser · <b>vuestro/a/os/as</b> euer · <b>su/sus</b> ihr (Pl.)</p>"
      "<p>Richtet sich nach dem <b>Besitz</b>, nicht nach dem Besitzer: <i>nuestras hijas</i>. Betont nachgestellt: <b>mío, tuyo, suyo</b> (cuadros míos).</p>",
      [
          mc("___ perro tiene ___ casita en el jardín.", "Unser Hund hat seine Hütte im Garten.", ["Nuestro / su", "Nuestro / mi", "Mi / tu", "Su / nuestra"]),
          mc("___ padres no entienden ___ gustos.", "Unsere Eltern verstehen unseren Geschmack nicht.", ["Nuestros / nuestros", "Nuestro / nuestras", "Sus / mis", "Mis / tu"]),
          mc("¿Cuáles son ___ hijos?", "Welche sind deine Kinder?", ["tus", "tu", "su", "mis"]),
          mc("Es ___ casa (de nosotros).", "Das ist unser Haus.", ["nuestra", "nuestro", "nuestras", "su"]),
          mc("___ hermanas viven en Madrid (de vosotros).", "Eure Schwestern leben in Madrid.", ["Vuestras", "Vuestros", "Vuestra", "Sus"]),
          mc("Señor Pérez, ¿es ___ coche?", "Herr Pérez, ist das Ihr Auto?", ["su", "tu", "mi", "vuestro"], "usted → su."),
          ty("mi hijo → ___ hijos", "meine Söhne / Kinder", ["mis"]),
          ty("tu amiga → ___ amigas", "deine Freundinnen", ["tus"]),
          od("Mein Lieblingsplatz ist mein Zimmer.", "Mi lugar favorito es mi habitación."),
      ])

topic("num", "Zahlen", [5, 20],
      "<p>16–29 zusammengeschrieben: <b>dieciséis, veinte, veintiuno, veintiséis</b>. Ab 31 mit <b>y</b>: <b>treinta y uno, cuarenta y siete</b>.</p>"
      "<p>100 = <b>cien</b>, 101 = ciento uno, 2026 = <b>dos mil veintiséis</b>.</p>",
      [
          mc("58", "", ["cincuenta y ocho", "cincuenta ocho", "quinientos ocho", "ochenta y cinco"]),
          mc("47", "", ["cuarenta y siete", "setenta y cuatro", "cuarenta siete", "cuatrocientos siete"]),
          mc("93", "", ["noventa y tres", "nueve y tres", "treinta y nueve", "novecientos tres"]),
          mc("26", "", ["veintiséis", "veinte y seis", "dieciséis", "sesenta y dos"]),
          mc("15", "", ["quince", "cinco", "cincuenta", "diecicinco"]),
          mc("2026", "", ["dos mil veintiséis", "dos mil veinte y seis", "veinte veintiséis", "dosmil veintiséis"]),
          ty("100", "", ["cien"]),
          ty("12", "", ["doce"]),
          ty("65", "", ["sesenta y cinco"]),
          ty("74", "", ["setenta y cuatro"]),
          ty("32", "", ["treinta y dos"]),
      ])

topic("hora", "Uhrzeit", [12, 13, 16],
      "<p><b>¿Qué hora es?</b> – <b>Es la una</b> / <b>Son las dos</b>. <b>y cuarto</b> (Viertel nach), <b>y media</b> (halb), <b>menos cuarto</b> (Viertel vor).</p>"
      "<p>Um wie viel Uhr? <b>¿A qué hora...?</b> – <b>A las nueve</b>. Tageszeit: <b>de la mañana / de la tarde / de la noche</b>.</p>",
      [
          mc("1:00", "Es ist ein Uhr.", ["Es la una.", "Son la una.", "Es las una.", "Son las uno."]),
          mc("3:30", "", ["Son las tres y media.", "Son las tres y treinta y media.", "Es la tres y media.", "Son las cuatro menos media."]),
          mc("7:45", "", ["Son las ocho menos cuarto.", "Son las siete menos cuarto.", "Son las ocho y cuarto.", "Es la siete y cuarto."]),
          mc("10:15", "", ["Son las diez y cuarto.", "Son las diez menos cuarto.", "Es la diez y cuarto.", "Son las once menos cuarto."]),
          mc("¿A qué hora llega el avión de Dortmund? – ___ las once.", "Um elf.", ["A", "En", "Son", "De"]),
          mc("El supermercado abre ___ 8.30 ___ 21.30.", "Der Supermarkt hat von 8.30 bis 21.30 offen.", ["de / a", "a / de", "en / a", "desde / hasta las"]),
          ty("2:00 → Son las ___.", "", ["dos"]),
          ty("9:30 → Son las nueve y ___.", "", ["media"]),
          od("Um wie viel Uhr fängst du an?", "¿A qué hora empiezas?"),
      ])

topic("stamm", "Stammwechsel e→ie, o→ue", [15, 16, 17, 27, 37, 39],
      "<p>In allen Formen außer nosotros/vosotros ändert sich der Stamm:</p>"
      "<p><b>e→ie</b>: empezar → emp<b>ie</b>zo, querer → qu<b>ie</b>ro, cerrar → c<b>ie</b>rra, preferir → pref<b>ie</b>ro</p>"
      "<p><b>o→ue</b>: poder → p<b>ue</b>do, almorzar → alm<b>ue</b>rzo, volver → v<b>ue</b>lvo, volar → v<b>ue</b>lo</p>"
      "<p>Aber: <b>empezamos, podemos, almorzáis</b>.</p>",
      [
          ty("empezar – yo ___", "ich fange an", ["empiezo"]),
          ty("almorzar – yo ___", "ich esse zu Mittag", ["almuerzo"]),
          ty("poder – yo ___", "ich kann", ["puedo"]),
          ty("volar – yo ___", "ich fliege", ["vuelo"]),
          ty("querer – tú ___", "du willst", ["quieres"]),
          ty("poder – nosotros ___", "wir können", ["podemos"]),
          mc("Las tiendas ___ a las 20 h.", "Die Läden schließen um 20 Uhr.", ["cierran", "cerran", "cierramos", "cierra"]),
          mc("¿A qué hora ___ (vosotros)?", "Um wie viel Uhr fangt ihr an?", ["empezáis", "empiezáis", "empiezan", "empezamos"]),
          mc("No ___ ir al cine esta tarde.", "Ich kann heute Nachmittag nicht ins Kino.", ["puedo", "podo", "puede", "podemos"]),
          mc("Nosotros ___ a las dos.", "Wir essen um zwei zu Mittag.", ["almorzamos", "almuerzamos", "almuerzan", "almorzo"]),
          od("Wir kommen am 10. Mai aus Deutschland nach Mallorca zurück.", "Volvemos de Alemania a Mallorca el día diez de mayo."),
          ty("No me ___ (acordarse) de su nombre.", "Ich erinnere mich nicht an seinen Namen.", ["acuerdo"], "acordarse: o → ue, reflexiv."),
          ty("¿Te ___ (acordarse) de la reunión de mañana?", "Denkst du an das Meeting morgen?", ["acuerdas"]),
          ty("Los niños ___ (volver) del colegio a las cinco.", "Die Kinder kommen um fünf von der Schule zurück.", ["vuelven"]),
          ty("Me ___ (reírse) mucho en clase.", "Ich lache viel im Unterricht.", ["río", "rio"], "reírse: e → i, mit Akzent: me río, te ríes, se ríe."),
          od("Wir erinnern uns gut an den Urlaub.", "Nos acordamos bien de las vacaciones."),
      ])

topic("yo", "Unregelmäßige ich-Formen", [15, 16, 27],
      "<p>Nur die ich-Form ist anders: <b>hacer → hago</b>, <b>salir → salgo</b>, <b>poner → pongo</b>, <b>recoger → recojo</b>, "
      "<b>saber → sé</b>, <b>conocer → conozco</b>, <b>tener → tengo</b>, <b>venir → vengo</b>, <b>ver → veo</b>.</p>",
      [
          ty("hacer – yo ___", "ich mache", ["hago"]),
          ty("salir – yo ___", "ich gehe aus", ["salgo"]),
          ty("recoger – yo ___", "ich hole ab / räume auf", ["recojo"]),
          ty("saber – yo ___", "ich weiß / kann", ["sé", "se"]),
          ty("poner – yo ___", "ich lege / stelle", ["pongo"]),
          ty("conocer – yo ___", "ich kenne", ["conozco"]),
          mc("Yo ___ los deberes por la tarde.", "Ich mache die Hausaufgaben am Nachmittag.", ["hago", "hace", "hacio", "haco"]),
          mc("Yo ___ a los niños a las cinco.", "Ich hole die Kinder um fünf ab.", ["recojo", "recogo", "recoge", "recojio"]),
          mc("Los viernes ___ de fiesta.", "Freitags gehe ich feiern.", ["salgo", "salo", "sale", "salimos"]),
      ])

topic("refl", "Reflexive Verben & Tagesablauf", [15],
      "<p>Das Pronomen steht vor dem Verb: <b>me, te, se, nos, os, se</b>.</p>"
      "<p>levantarse: <b>me levanto, te levantas, se levanta, nos levantamos, os levantáis, se levantan</b>. "
      "Ebenso: ducharse, vestirse (me visto), acostarse (me acuesto), alegrarse de.</p>",
      [
          mc("Yo ___ levanto a las siete.", "Ich stehe um sieben auf.", ["me", "te", "se", "nos"]),
          mc("Mi mujer ___ ducha por la mañana.", "Meine Frau duscht morgens.", ["se", "me", "te", "nos"]),
          mc("Nosotros ___ acostamos tarde.", "Wir gehen spät ins Bett.", ["nos", "se", "os", "me"]),
          mc("¿A qué hora ___ levantas?", "Um wie viel Uhr stehst du auf?", ["te", "se", "me", "os"]),
          mc("Ella ___ alegra mucho de vivir en Mallorca.", "Sie freut sich sehr, auf Mallorca zu leben.", ["se", "le", "me", "la"]),
          ty("acostarse – yo me ___", "ich gehe ins Bett", ["acuesto"]),
          ty("vestirse – yo me ___", "ich ziehe mich an", ["visto"]),
          od("Ich stehe um sieben auf und dusche.", "Me levanto a las siete y me ducho."),
      ])

topic("ir", "ir & ir a + Infinitiv", [17, 27],
      "<p>ir: <b>voy, vas, va, vamos, vais, van</b> – ir <b>a</b> + Ort (a + el = <b>al</b>): <i>Voy al mercado.</i></p>"
      "<p>Nahe Zukunft: <b>ir a + Infinitiv</b>: <i>¿Qué vas a hacer mañana? – Voy a visitar a mis padres.</i></p>"
      "<p>Verkehrsmittel: <b>en</b> avión, en coche, en tren – aber <b>a pie</b>.</p>",
      [
          mc("Mañana ___ a Mallorca en avión.", "Morgen fliege ich nach Mallorca.", ["voy", "va", "vamos", "soy"]),
          mc("¿Qué ___ a hacer mañana?", "Was machst du morgen?", ["vas", "va", "voy", "vais"]),
          mc("¿Qué va ___ hacer Pilar?", "Was wird Pilar machen?", ["a", "de", "en", "—"]),
          mc("Vamos ___ cine.", "Wir gehen ins Kino.", ["al", "a el", "en el", "del"], "a + el = al."),
          mc("Voy a Palma ___ coche.", "Ich fahre mit dem Auto nach Palma.", ["en", "con", "a", "de"]),
          mc("Mis hijos van al colegio ___ pie.", "Meine Kinder gehen zu Fuß zur Schule.", ["a", "en", "de", "con"]),
          ty("ir – nosotros ___", "wir gehen", ["vamos"]),
          ty("ir – ellos ___", "sie gehen", ["van"]),
          od("Ich werde meine Eltern in Granada besuchen.", "Voy a visitar a mis padres en Granada."),
          od("Wohin fährst du an Weihnachten?", "¿Adónde vas a ir en Navidades?"),
      ])

topic("prep", "a, en, de – wohin, wo, woher", [17],
      "<p><b>a</b> = wohin (ir a Madrid) · <b>en</b> = wo / womit (estar en casa, en tren) · <b>de</b> = woher (venir de Roma).</p>"
      "<p>¿Adónde...? – a... · ¿Dónde...? – en... · ¿De dónde...? – de...</p>",
      [])  # Übungen aus der Excel

topic("dem", "Demonstrativa este / ese / aquel", [21],
      "<p><b>este, esta, estos, estas</b> (hier, bei mir) · <b>ese, esa, esos, esas</b> (da, bei dir) · <b>aquel, aquella, aquellos, aquellas</b> (dort). Neutral: <b>esto, eso, aquello</b>.</p>",
      [])  # Übungen kommen aus der Excel (Sheet "Übungen")

topic("adj", "Adjektive angleichen", [6, 27],
      "<p>Adjektive richten sich nach Geschlecht und Zahl: <b>pequeño/pequeña/pequeños/pequeñas</b>.</p>"
      "<p>Auf <b>-e</b> oder Konsonant: nur Plural (grande → grandes, difícil → difíciles). Nationalität: alemán → alemana.</p>",
      [])  # Übungen aus der Excel ergänzt

topic("pos_ort", "Ortsangaben", [22, 23],
      "<p><b>encima de / sobre</b> auf · <b>debajo de</b> unter · <b>delante de</b> vor · <b>detrás de</b> hinter · <b>al lado de</b> neben · "
      "<b>entre ... y ...</b> zwischen · <b>a la derecha / izquierda de</b> rechts/links · <b>dentro / fuera de</b> innen/außen.</p>"
      "<p><b>de + el = del</b>, <b>a + el = al</b>.</p>",
      [])  # aus Excel (Sheet "Übungen Position")

topic("saber", "saber oder poder", [27],
      "<p><b>saber</b> + Infinitiv = etwas gelernt haben / können: <i>¿Sabes hablar inglés? Pilar sabe esquiar.</i></p>"
      "<p><b>poder</b> = können im Sinne von Möglichkeit/Erlaubnis: <i>No puedo, tengo que trabajar. ¿Puedo pasar?</i></p>"
      "<p>sé, sabes, sabe, sabemos, sabéis, saben · puedo, puedes, puede, podemos, podéis, pueden</p>",
      [
          mc("¿___ hablar inglés? – Sí, sé hablar inglés.", "Kannst du Englisch?", ["Sabes", "Puedes", "Conoces", "Sabe"]),
          mc("Hoy no ___ ir, tengo que trabajar.", "Heute kann ich nicht kommen, ich muss arbeiten.", ["puedo", "sé", "sabo", "pudo"]),
          mc("Pilar ___ esquiar muy bien.", "Pilar kann sehr gut Ski fahren.", ["sabe", "puede", "conoce", "es"], "gelernte Fähigkeit → saber."),
          mc("En Sierra Nevada se ___ esquiar.", "In der Sierra Nevada kann man Ski fahren.", ["puede", "sabe", "pueden", "hay"]),
          mc("¿___ abrir la ventana, por favor?", "Kannst du bitte das Fenster öffnen?", ["Puedes", "Sabes", "Sabe", "Podes"]),
          mc("No ___ todavía.", "Ich weiß es noch nicht.", ["sé", "puedo", "sabo", "conozco"]),
          mc("¿___ tocar un instrumento? – Sí, el piano.", "Können Sie ein Instrument spielen?", ["Sabe", "Puede", "Sé", "Toca"]),
          ty("saber – yo ___", "ich weiß", ["sé", "se"]),
          ty("poder – ellos ___", "sie können", ["pueden"]),
      ])

topic("compras", "Einkaufen: ¿Cuánto cuesta?", [20, 21, 26, 38, 39],
      "<p><b>¿Cuánto cuesta</b> + Singular? · <b>¿Cuánto cuestan</b> + Plural? · <b>¿Cuánto es (todo)?</b> · <b>¿Me cobra / me cobras?</b></p>"
      "<p>Bestellen: <b>Quisiera</b> + Sache/Verb, <b>Póngame</b> ..., ¿Algo más? – No, nada más, gracias.</p>",
      [
          mc("¿Cuánto ___ estas naranjas?", "Wie viel kosten diese Orangen?", ["cuestan", "cuesta", "es", "son"]),
          mc("¿Cuánto ___ el pan?", "Wie viel kostet das Brot?", ["cuesta", "cuestan", "costa", "son"]),
          mc("¿Desea algo más? – No, no quiero ___ más.", "Möchten Sie noch etwas? – Nein, nichts mehr.", ["nada", "algo", "nunca", "no"]),
          mc("___ reservar una mesa para dos.", "Ich möchte einen Tisch für zwei reservieren.", ["Quisiera", "Quiere", "Tengo", "Puedo de"]),
          mc("¿Me ___, por favor?", "Kann ich bitte zahlen? (Kassieren Sie?)", ["cobra", "paga", "cuesta", "da"]),
          od("Wie viel macht alles?", "¿Cuánto es todo?"),
          od("Ein Kilo Tomaten, bitte.", "Un kilo de tomates, por favor."),
          ty("¿A cuánto ___ las gambas?", "Was kosten die Garnelen (pro Kilo)?", ["están"], "Marktpreise: ¿A cuánto está/están? – estar richtet sich nach der Ware."),
          ty("___ medio kilo de gambas, por favor.", "Geben Sie mir bitte ein halbes Kilo Garnelen.", ["Póngame", "Pongame"], "poner im Imperativ (usted) + me: Póngame."),
          ty("Las gambas ___ de llegar de la costa.", "Die Garnelen sind gerade von der Küste gekommen.", ["acaban"], "acabar de + Infinitiv = gerade etwas getan haben."),
          ty("La tienda está ___ hasta las ocho.", "Das Geschäft ist bis acht Uhr geöffnet.", ["abierta"], "abierto/abierta richtet sich nach la tienda."),
          ty("Los bancos ___ (cerrar) a las dos.", "Die Banken schließen um zwei.", ["cierran"], "cerrar: e → ie."),
          od("Ich habe gerade eingekauft.", "Acabo de hacer la compra."),
          od("Nehmen wir einen Einkaufswagen?", "¿Cogemos un carrito?"),
          od("Viele Geschäfte schließen mittags.", "Muchas tiendas cierran a mediodía."),
      ])

topic("tiempo", "Wetter mit hacer", [17],
      "<p><b>Hace</b> buen tiempo / mal tiempo / calor / frío / sol / viento. <b>Llueve</b> (es regnet), <b>está nublado</b>.</p>"
      "<p>¿Qué tiempo hace en Palma?</p>",
      [
          mc("Hoy ___ buen tiempo en Palma.", "Heute ist schönes Wetter in Palma.", ["hace", "es", "está", "hay"]),
          mc("En agosto ___ mucho calor.", "Im August ist es sehr heiß.", ["hace", "es", "tiene", "está"]),
          mc("¿Qué tiempo ___?", "Wie ist das Wetter?", ["hace", "es", "está", "hay"]),
          mc("Hoy ___ nublado.", "Heute ist es bewölkt.", ["está", "hace", "es", "hay"]),
          od("Heute ist schlechtes Wetter.", "Hoy hace mal tiempo."),
      ])

topic("frec", "Häufigkeit", [8, 11, 28],
      "<p><b>siempre</b> immer · <b>casi siempre</b> fast immer · <b>a menudo / con frecuencia</b> oft · <b>a veces / algunas veces</b> manchmal · "
      "<b>casi nunca</b> fast nie · <b>nunca</b> nie.</p><p><b>Nunca</b> vor dem Verb – oder <b>no</b> + Verb + nunca.</p>",
      [
          mc("___ como en casa los lunes.", "Ich esse manchmal montags zu Hause.", ["A veces", "Nunca no", "A vez", "Veces"]),
          mc("No voy ___ al gimnasio.", "Ich gehe nie ins Fitnessstudio.", ["nunca", "siempre", "a veces", "casi"]),
          mc("Mi hermano ___ llega tarde.", "Mein Bruder kommt immer zu spät.", ["siempre", "nunca no", "a menudo de", "veces"]),
          mc("Vamos a la playa ___.", "Wir gehen oft an den Strand.", ["a menudo", "a menos", "en menudo", "de frecuencia"]),
          od("Ich trinke fast nie Kaffee.", "Casi nunca bebo café."),
      ])


topic("conect", "Konnektoren (Satzverbinder)", [28],
      "<p><b>Gegensatz:</b> pero, sin embargo, no obstante (formell), aunque (obwohl), a pesar de + Nomen/Infinitiv (trotz).</p>"
      "<p><b>Grund / Folge:</b> porque, ya que, como (nur am Satzanfang) · así que, por eso, por lo tanto.</p>"
      "<p><b>Erklären / Gliedern:</b> es decir, o sea (umgangssprachlich), de hecho, por un lado … por otro lado, en resumen.</p>"
      "<p><b>Immer mit Subjuntivo:</b> para que, antes de que, a menos que, sin que, con tal de que (kommt später im Kurs).</p>",
      [
          mc("___ llueve, no vamos a la playa.", "Da es regnet, gehen wir nicht an den Strand.", ["Como", "Porque", "Aunque", "Así que"], "Grund am Satzanfang → como."),
          mc("Estoy cansado, ___ me voy a casa.", "Ich bin müde, also gehe ich nach Hause.", ["así que", "aunque", "sin embargo", "a pesar de"]),
          mc("Quiero ir; ___, no tengo tiempo.", "Ich will hingehen; ich habe jedoch keine Zeit.", ["sin embargo", "por lo tanto", "ya que", "es decir"]),
          mc("___ la lluvia, salimos a pasear.", "Trotz des Regens gehen wir spazieren.", ["A pesar de", "Aunque", "Sin embargo", "Como"], "a pesar de + Nomen."),
          mc("___ estoy cansado, voy al gimnasio.", "Obwohl ich müde bin, gehe ich ins Fitnessstudio.", ["Aunque", "A pesar de", "Así que", "Ya que"]),
          mc("No voy a la fiesta ___ tengo que trabajar.", "Ich gehe nicht zur Party, da ich arbeiten muss.", ["ya que", "así que", "aunque", "sin embargo"]),
          mc("Vivo en Palma, ___, en Mallorca.", "Ich wohne in Palma, das heißt auf Mallorca.", ["es decir", "sin embargo", "aunque", "por lo tanto"]),
          mc("___, el viaje fue muy bonito.", "Zusammenfassend war die Reise sehr schön.", ["En resumen", "A menos que", "Sin que", "Aunque"]),
          ty("einerseits = por un ___", "einerseits", ["lado"]),
          od("Andererseits ist es sehr teuer.", "Por otro lado, es muy caro."),
      ])


topic("perfecto", "Pretérito perfecto (he hablado)", [32, 33, 34, 35, 36, 37],
      "<p>Bildung: <b>haber</b> im Präsens + <b>Partizip</b>: he, has, ha, hemos, habéis, han + habl<b>ado</b> / com<b>ido</b> / viv<b>ido</b>.</p>"
      "<p>Verwendung: Abgeschlossenes in einem noch nicht beendeten Zeitraum (<i>hoy, esta mañana, esta semana, este año</i>) und Erfahrungen ohne festen Zeitpunkt "
      "(<i>ya, todavía no, alguna vez, nunca, muchas veces</i>).</p>"
      "<p>Unregelmäßig: abrir → <b>abierto</b>, decir → <b>dicho</b>, escribir → <b>escrito</b>, hacer → <b>hecho</b>, morir → <b>muerto</b>, poner → <b>puesto</b>, "
      "romper → <b>roto</b>, ver → <b>visto</b>, volver → <b>vuelto</b>, cubrir → <b>cubierto</b>.</p>"
      "<p>Reflexiv: Pronomen vor haber – <i>Hoy <b>me he</b> levantado a las siete.</i> Das Partizip bleibt unverändert.</p>"
      "<p>Negation: Stehen <b>nunca, tampoco, nada, nadie</b> nach dem Verb, braucht es zusätzlich <b>no</b> davor: <i>No he estado nunca aquí</i> = <i>Nunca he estado aquí</i>; <i>No ha venido nadie</i> = <i>Nadie ha venido</i>. "
      "<b>ya</b> und <b>todavía</b> können vor oder nach dem Verb stehen: <i>Todavía no he comido</i> = <i>No he comido todavía</i>.</p>"
      "<p>gustar im Perfekt: Das Verb richtet sich nach dem, was gefällt – <i>¿Te <b>ha</b> gustado la película?</i> / <i>¿Te <b>han</b> gustado las películas?</i> "
      "Ebenso: <i>Lo hemos pasado bien.</i> (pasarlo bien = sich amüsieren).</p>",
      [
          mc("Hoy ___ hablado con mi profesora.", "Heute habe ich mit meiner Lehrerin gesprochen.", ["he", "ha", "hemos", "estoy"]),
          mc("¿___ comido paella alguna vez?", "Hast du schon einmal Paella gegessen?", ["Has", "Ha", "Habéis", "Eres"]),
          mc("Esta semana nosotros ___ trabajado mucho.", "Diese Woche haben wir viel gearbeitet.", ["hemos", "habemos", "han", "habéis"]),
          mc("¿Quién ha ___ la ventana?", "Wer hat das Fenster geöffnet?", ["abierto", "abrido", "abrito", "abierta"], "abrir → abierto (unregelmäßig)."),
          mc("Todavía no he ___ los deberes.", "Ich habe die Hausaufgaben noch nicht gemacht.", ["hecho", "hacido", "hacho", "dicho"]),
          mc("Juan ha ___ a casa.", "Juan ist nach Hause zurückgekehrt.", ["vuelto", "volvido", "vuelvo", "volto"]),
          mc("Esta mañana no ___ he duchado.", "Heute Morgen habe ich nicht geduscht.", ["me", "se", "te", "nos"], "Reflexivpronomen steht vor haber."),
          ty("escribir → Partizip", "geschrieben", ["escrito"]),
          ty("poner (vosotros) → Perfekt", "ihr habt gelegt/gestellt", ["habéis puesto", "habeis puesto"]),
          ty("ver (ustedes) → Perfekt", "Sie haben gesehen", ["han visto"]),
          od("Ich habe in Berlin gewohnt.", "He vivido en Berlín."),
          od("Heute bin ich um sieben aufgestanden.", "Hoy me he levantado a las siete."),
          mc("___ ha llamado nadie.", "Niemand hat angerufen.", ["No", "Nunca", "Ya", "Sí"], "nadie nach dem Verb → zusätzlich no davor."),
          mc("Nadie ___ venido.", "Niemand ist gekommen.", ["ha", "no ha", "han", "es"], "nadie vor dem Verb → kein zusätzliches no."),
          mc("No he fumado ___.", "Ich habe nie geraucht.", ["nunca", "siempre", "ya", "también"]),
          mc("¿Has comprado el regalo? – Sí, ___ lo he comprado.", "Hast du das Geschenk gekauft? – Ja, ich habe es schon gekauft.", ["ya", "todavía", "nunca", "nadie"]),
          mc("¿Has llamado a tu madre? – No, todavía no la ___ llamado.", "Hast du deine Mutter angerufen? – Nein, ich habe sie noch nicht angerufen.", ["he", "ha", "has", "estoy"]),
          mc("Esta semana ha ___ mucho.", "Diese Woche hat es viel geregnet.", ["llovido", "llovida", "llueve", "lloviendo"]),
          mc("Yo ___ he comido tampoco.", "Ich habe auch nicht gegessen.", ["no", "ya", "nunca", "nada"], "tampoco nach dem Verb → no davor."),
          ty("devolver (yo) → Perfekt", "ich habe zurückgegeben", ["he devuelto"], "devolver → devuelto (wie volver)."),
          ty("romper (él) → Perfekt", "er hat zerbrochen", ["ha roto"], "romper → roto (unregelmäßig)."),
          od("Ich bin noch nie in Paris gewesen.", "No he estado nunca en París."),
          od("Ich habe die Stiefel zurückgegeben.", "He devuelto las botas."),
          mc("¿Te ___ gustado la película?", "Hat dir der Film gefallen?", ["ha", "has", "han", "he"], "gustar richtet sich nach la película (Singular)."),
          mc("¿Te ___ gustado las películas?", "Haben dir die Filme gefallen?", ["han", "ha", "has", "habéis"], "gustar richtet sich nach las películas (Plural)."),
          mc("Ayer no, pero hoy ___ he despedido de Ana.", "Heute habe ich mich von Ana verabschiedet.", ["me", "se", "te", "nos"], "despedirse: Pronomen vor haber."),
          mc("Esta tarde mi padre se ha ___ en la calle.", "Heute Nachmittag ist mein Vater auf der Straße hingefallen.", ["caído", "caido", "caer", "caí"], "caer → caído (mit Akzent)."),
          mc("El director me ha ___ muy mala cara.", "Der Direktor hat mich sehr missmutig angeschaut.", ["puesto", "ponido", "poniendo", "pongo"]),
          mc("Hoy he ___ 25 informes.", "Heute habe ich 25 Berichte geschrieben.", ["escrito", "escribido", "escribo", "escrita"]),
          ty("pasarlo bien (nosotros) → Perfekt", "wir haben uns gut amüsiert", ["lo hemos pasado bien"]),
          ty("despedirse (yo) → Perfekt", "ich habe mich verabschiedet", ["me he despedido"]),
          od("Ich hatte einen schrecklichen Tag.", "He tenido un día horrible."),
          od("Ich bin zu spät zur Bank gekommen.", "He llegado tarde al banco."),
          mc("Este año mis padres se ___ mudado a Grecia.", "Dieses Jahr sind meine Eltern nach Griechenland umgezogen.", ["han", "ha", "hemos", "son"], "mudarse: Pronomen se vor haber, Plural → han."),
          mc("¿Ya ___ ayudado a tu hermano con la mudanza?", "Hast du deinem Bruder schon beim Umzug geholfen?", ["has", "ha", "he", "eres"]),
          ty("volver (yo) → Perfekt", "ich bin zurückgekehrt", ["he vuelto"], "volver → vuelto (unregelmäßig)."),
          od("Ich bin über Frankfurt zurückgeflogen.", "He vuelto por Fráncfort."),
          ty("¿Qué ___ (tú – hacer) este fin de semana?", "Was hast du dieses Wochenende gemacht?", ["has hecho"], "hacer → hecho (unregelmäßig)."),
          ty("Este fin de semana ___ (yo – ir) al cine con mis amigos.", "Dieses Wochenende bin ich mit meinen Freunden ins Kino gegangen.", ["he ido"]),
          ty("¿Qué película ___ (vosotros – ver)?", "Welchen Film habt ihr gesehen?", ["habéis visto", "habeis visto"], "ver → visto."),
          ty("El domingo ___ (yo – levantarse) tarde.", "Am Sonntag bin ich spät aufgestanden.", ["me he levantado"], "Reflexivpronomen vor haber."),
          ty("Esta mañana ___ (nosotras – encontrar) a nuestros primos.", "Heute Morgen haben wir unsere Cousins getroffen.", ["hemos encontrado"]),
          ty("Hoy ___ (yo – quedarse) en casa porque estaba cansado.", "Heute bin ich zu Hause geblieben, weil ich müde war.", ["me he quedado"]),
          od("Dieses Wochenende habe ich einen Ausflug nach Palma gemacht.", "Este fin de semana he hecho una excursión a Palma."),
          od("Wir sind zu Fuß durch die Altstadt gegangen.", "Hemos ido a pie por el casco viejo."),
          od("Wir haben zwei Stunden in der Sonne gelegen.", "Hemos tomado el sol dos horas."),
          od("Heute habe ich einen Spaziergang durch den Park gemacht.", "Hoy he dado un paseo por el parque."),
      ])


topic("dativ", "Dativ: me, te, le, nos, os, les", [41],
      "<p>Das <b>indirekte Objekt</b> (Dativ: <i>wem?</i>) steht als Pronomen <b>vor dem konjugierten Verb</b>:</p>"
      "<p><b>me</b> (mir), <b>te</b> (dir), <b>le</b> (ihm/ihr/Ihnen), <b>nos</b> (uns), <b>os</b> (euch), <b>les</b> (ihnen/Ihnen).</p>"
      "<p><b>Me</b> da un libro. · <b>Le</b> escribo un correo a mi madre. · <b>Nos</b> traen la comida.</p>"
      "<p>Beim Infinitiv hängt es hinten dran: <b>Quiero darle</b> un regalo (oder: <b>Le</b> quiero dar un regalo).</p>"
      "<p>Auch <b>gustar</b> und <b>parecer</b> arbeiten mit dem Dativ: <b>me gusta</b> beber cerveza, <b>me gustan</b> los zapatos rojos (Plural!), <b>¿te parece</b> bien?, <b>no nos gusta</b>. Mit <b>a mí, a ti, a él …</b> kann man betonen oder klären, wer gemeint ist (<i>¿A quién?</i>).</p>",
      [
          mc("Ana ___ da un regalo.", "Ana gibt mir ein Geschenk.", ["me", "te", "le", "nos"]),
          mc("Carlos ___ escribe a su madre.", "Carlos schreibt seiner Mutter.", ["le", "les", "me", "os"], "su madre = eine Person → le."),
          mc("Nosotros ___ compramos flores a nuestras abuelas.", "Wir kaufen unseren Großmüttern Blumen.", ["les", "le", "nos", "os"], "mehrere Personen → les."),
          mc("Mi padre ___ trae el desayuno a nosotros.", "Mein Vater bringt uns das Frühstück.", ["nos", "os", "les", "me"]),
          mc("¿___ parece bien el plan, chicos?", "Findet ihr den Plan gut, Jungs?", ["Os", "Les", "Nos", "Te"], "vosotros → os."),
          mc("Me ___ los zapatos rojos.", "Mir gefallen die roten Schuhe.", ["gustan", "gusta", "gusto", "gustas"], "gustar richtet sich nach dem, was gefällt (Plural)."),
          mc("No nos ___ la cerveza.", "Uns gefällt das Bier nicht.", ["gusta", "gustan", "gustamos", "gusto"]),
          mc("¿A quién ___ das el libro? – A María.", "Wem gibst du das Buch? – Maria.", ["le", "les", "te", "lo"]),
          mc("Quiero ___ un regalo a mi madre.", "Ich möchte meiner Mutter ein Geschenk geben.", ["darle", "darlo", "dale", "le dar"], "Am Infinitiv hängt das Pronomen hinten dran."),
          mc("A ellos ___ gusta bailar.", "Ihnen gefällt es zu tanzen.", ["les", "le", "los", "se"]),
          mc("¿Qué ___ parece la idea a ti?", "Wie findest du die Idee?", ["te", "me", "le", "os"]),
          ty("A mi hermana ___ escribo una carta.", "Ich schreibe meiner Schwester einen Brief.", ["le"]),
          ty("Yo ___ doy los libros a ellos.", "Ich gebe ihnen die Bücher.", ["les"]),
          ty("Isa ___ explica la gramática a nosotros.", "Isa erklärt uns die Grammatik.", ["nos"]),
          ty("Sí, ___ ha gustado mucho la película.", "Ja, mir hat der Film sehr gefallen.", ["me"], "Dativ vor haber: me ha gustado."),
          ty("(a mí) ___ gusta beber cerveza.", "Ich trinke gern Bier.", ["me"]),
          ty("Ich trinke gern Bier.", "gustar + beber cerveza", ["me gusta beber cerveza"]),
          ty("Uns gefällt das nicht.", "gustar + no", ["no nos gusta"]),
          od("Mir gefallen die roten Schuhe.", "Me gustan los zapatos rojos."),
          od("Uns gefällt das Bier nicht.", "No nos gusta la cerveza."),
          od("Ich schreibe ihm eine E-Mail.", "Le escribo un correo."),
          od("Wir bringen euch das Essen.", "Os traemos la comida."),
      ])


topic("gustar", "gustar & Co.: encantar, doler, interesar, parecer", [41, 42],
      "<p>Bei <b>gustar</b> ist das, was gefällt, das Subjekt. Die Person steht im Dativ davor: <b>me, te, le, nos, os, les</b>.</p>"
      "<p>Singular oder Infinitiv → <b>gusta</b>: <i>Me gusta el fútbol. Me gusta nadar.</i> · Plural → <b>gustan</b>: <i>Me gustan los libros.</i></p>"
      "<p>Betonen oder klären mit <b>a mí, a ti, a él/ella/usted, a nosotros, a vosotros, a ellos</b>: <i>A Manuel no le gusta ir a la playa.</i> Verneint: <b>no</b> steht vor dem Pronomen.</p>"
      "<p>Genauso funktionieren <b>encantar</b> (sehr gefallen), <b>doler</b> (wehtun: <i>me duele la cabeza, me duelen los pies</i>), <b>interesar</b>, <b>importar</b> (<i>no me importa</i> = es macht mir nichts aus) und <b>parecer</b> (<i>me parece interesante</i>).</p>"
      "<p>Achtung: <b>parecerse a</b> (jemandem ähneln) ist reflexiv: <i>Mi hijo <b>se parece a</b> mí.</i> · <i>¿Te gusto? – Me gustas.</i> = Gefalle ich dir? – Du gefällst mir.</p>",
      [
          ty("A mí no ___ ___ los yogures.", "Ich mag keinen Joghurt.", ["me gustan"], "los yogures = Plural."),
          ty("A Manuel no ___ ___ ir a la playa.", "Manuel geht nicht gern an den Strand.", ["le gusta"], "Infinitiv → immer gusta."),
          ty("A nuestros abuelos ___ ___ los puzles.", "Unsere Großeltern mögen Puzzles.", ["les gustan"]),
          ty("A ti y a mí ___ ___ la primavera.", "Dir und mir gefällt der Frühling.", ["nos gusta"], "ti y mí = wir → nos."),
          ty("A vosotros ___ ___ el chocolate.", "Ihr mögt Schokolade.", ["os gusta"]),
          ty("A mi hijo ___ ___ (doler) los oídos.", "Meinem Sohn tun die Ohren weh.", ["le duelen"], "doler: o→ue, Plural wegen los oídos."),
          ty("A los niños ___ ___ (encantar) los juguetes.", "Die Kinder lieben die Spielsachen.", ["les encantan"]),
          ty("¿Qué ___ ___ (parecer) la película? – Me ha gustado mucho.", "Wie findest du den Film? – Er hat mir sehr gefallen.", ["te parece"]),
          ty("Mi hija ___ ___ mucho a su madre.", "Meine Tochter sieht ihrer Mutter sehr ähnlich.", ["se parece"], "parecerse a: reflexiv."),
          od("Ich habe Kopfschmerzen.", "Me duele la cabeza."),
          od("Es macht mir nichts aus zu warten.", "No me importa esperar."),
          od("Uns interessieren historische Filme.", "Nos interesan las películas históricas."),
          od("Was machst du gern in deiner Freizeit?", "¿Qué te gusta hacer en tu tiempo libre?"),
          od("Gefalle ich dir? – Ja, du gefällst mir sehr.", "¿Te gusto? – Sí, me gustas mucho."),
          ty("No ___ ___ ir al cine.", "Wir gehen nicht gern ins Kino.", ["nos gusta"], "Wortstellung: no + nos + gusta (nicht: nos no gusta)."),
          ty("A mis hijos ___ ___ levantarse tarde.", "Meine Kinder stehen gern spät auf.", ["les gusta"], "Infinitiv → gusta; levantarse bleibt im Infinitiv."),
          ty("A mis hijos ___ ___ las películas de dibujos.", "Meine Kinder mögen Zeichentrickfilme.", ["les gustan"], "las películas = Plural → gustan."),
          od("Ich stehe gern spät auf.", "Me gusta levantarme tarde.", "Nach gustar folgt der Infinitiv, das Reflexivpronomen hängt am Infinitiv."),
          od("Ich fliege lieber.", "Me gusta más ir en avión.", "ir en avión, nicht al avión."),
      ])

topic("desde", "Seit: desde / desde hace", [43, 45],
      "<p><b>desde</b> + Zeitpunkt (Datum, Monat, Jahr, Uhrzeit): <i>Estudio español <b>desde</b> enero de 2026.</i> · <i>Vivo en Mallorca desde 2025.</i></p>"
      "<p><b>desde hace</b> + Zeitraum (Dauer): <i>Estudio español <b>desde hace</b> once meses.</i> · <i>Trabajo aquí desde hace dos años.</i></p>"
      "<p>Das Verb steht im <b>Präsens</b>, weil es noch andauert (deutsch auch: ich lerne seit …). Frage: <i>¿Desde cuándo …?</i> (seit wann) · <i>¿Cuánto tiempo hace que …?</i></p>",
      [
          ty("Vivimos en Palma ___ 2025.", "Wir wohnen seit 2025 in Palma.", ["desde"], "2025 = Zeitpunkt."),
          ty("Vivimos en Palma ___ ___ un año.", "Wir wohnen seit einem Jahr in Palma.", ["desde hace"], "un año = Zeitraum."),
          ty("Estudio español ___ enero.", "Ich lerne seit Januar Spanisch.", ["desde"]),
          ty("La niña está enferma ___ ___ tres días.", "Das Mädchen ist seit drei Tagen krank.", ["desde hace"]),
          ty("Te espero ___ las diez.", "Ich warte seit zehn Uhr auf dich.", ["desde"]),
          ty("No veo a mis padres ___ ___ dos meses.", "Ich sehe meine Eltern seit zwei Monaten nicht.", ["desde hace"]),
          ty("¿___ ___ estudias español?", "Seit wann lernst du Spanisch?", ["desde cuándo", "desde cuando"]),
          od("Ich lerne seit elf Monaten Spanisch.", "Estudio español desde hace once meses."),
          od("Die Kinder gehen seit September in diese Schule.", "Los niños van a este colegio desde septiembre."),
          od("Ich arbeite seit zwei Wochen mit Isa.", "Trabajo con Isa desde hace dos semanas."),
          ty("Mi cuñado vive en Palma ___ ___ cinco años.", "Mein Schwager wohnt seit fünf Jahren in Palma.", ["desde hace"], "cinco años = Zeitraum."),
          ty("No como turrón ___ la Navidad pasada.", "Ich habe seit letztem Weihnachten keinen Turrón gegessen.", ["desde"], "la Navidad pasada = Zeitpunkt."),
          od("Mir tut seit gestern der Kopf weh.", "Me duele la cabeza desde ayer."),
      ])

topic("quedar", "quedar, quedarse, quedar con & acabar de", [44],
      "<p><b>quedar</b> = übrig sein: <i>No <b>quedan</b> cervezas.</i> (kein Bier mehr da) · <i>¿Queda pan?</i></p>"
      "<p><b>quedarse</b> = bleiben: <i>Hoy <b>nos quedamos</b> en casa.</i></p>"
      "<p><b>quedar con</b> alguien = sich verabreden: <i><b>He quedado con</b> Isa a las once.</i> · <i>¿A qué hora <b>hemos quedado</b>?</i></p>"
      "<p><b>acabar de</b> + Infinitiv = gerade etwas getan haben: <i><b>Acabo de</b> comer.</i> (Ich habe gerade gegessen.)</p>"
      "<p>Dank mit <b>por</b>: <i>Gracias por el regalo / por venir.</i> · Gerade Vergangenes im Perfekt: <i>Perdona, no te <b>he entendido</b>.</i></p>",
      [
          ty("No ___ leche en la nevera.", "Es ist keine Milch mehr im Kühlschrank.", ["queda"], "quedar = übrig sein; leche = Singular."),
          ty("No ___ cervezas.", "Es ist kein Bier mehr da.", ["quedan"], "cervezas = Plural."),
          ty("Hoy llueve, ___ ___ en casa.", "Heute regnet es, wir bleiben zu Hause.", ["nos quedamos"]),
          ty("Esta tarde he ___ con Isa.", "Heute Nachmittag bin ich mit Isa verabredet.", ["quedado"]),
          ty("¿A qué hora ___ ___?", "Um wie viel Uhr sind wir verabredet?", ["hemos quedado"]),
          ty("___ ___ comer, no tengo hambre.", "Ich habe gerade gegessen, ich habe keinen Hunger.", ["acabo de"]),
          ty("Los niños ___ ___ llegar del colegio.", "Die Kinder sind gerade aus der Schule gekommen.", ["acaban de"]),
          ty("Gracias ___ venir.", "Danke, dass du gekommen bist.", ["por"]),
          ty("Perdona, no te he ___.", "Entschuldige, ich habe dich nicht verstanden.", ["entendido"]),
          od("Ich rufe Sie in zehn Minuten noch einmal an.", "Le llamo otra vez en diez minutos."),
          od("Ich bleibe heute Abend zu Hause.", "Esta noche me quedo en casa."),
          od("Der Handwerker ist gerade gegangen.", "El técnico acaba de irse."),
      ])


topic("fiestas", "Feste & Bräuche: se celebra, es típico, Datum", [45],
      "<p>Unpersönlich mit <b>se</b> (man / wird): <i>El 24 de diciembre <b>se celebra</b> la Nochebuena.</i> · Plural: <i>En Navidad <b>se cantan</b> villancicos.</i></p>"
      "<p><b>es típico / es costumbre</b> + <b>Infinitiv</b>: <i>Es típico hacer bromas. · Es costumbre comer las doce uvas.</i></p>"
      "<p>Datum: <b>el</b> + Zahl + <b>de</b> + Monat: <i>el 31 de diciembre</i> (am 31. Dezember, ohne en). Bei Festen steht <b>en</b>: <i>en Navidad, en Nochebuena, en Nochevieja</i>.</p>"
      "<p>Vorsicht: <b>se dan los regalos</b> = sie geben <i>einander</i> die Geschenke (gegenseitig).</p>",
      [
          ty("El 24 de diciembre ___ ___ la Nochebuena.", "Am 24. Dezember wird Heiligabend gefeiert.", ["se celebra"], "la Nochebuena = Singular."),
          ty("En Navidad ___ ___ (cantar) villancicos.", "An Weihnachten werden Weihnachtslieder gesungen.", ["se cantan"], "villancicos = Plural."),
          ty("En España ___ ___ (comer) mucho turrón en Navidad.", "In Spanien isst man an Weihnachten viel Turrón.", ["se come"]),
          ty("Es típico ___ bromas el 28 de diciembre.", "Es ist üblich, am 28. Dezember Streiche zu spielen.", ["hacer"], "es típico + Infinitiv."),
          ty("Es ___ comer doce uvas a medianoche.", "Es ist Brauch, um Mitternacht zwölf Trauben zu essen.", ["costumbre"]),
          ty("La fiesta es ___ 31 de diciembre.", "Die Feier ist am 31. Dezember.", ["el"], "Datum: el + Zahl + de + Monat, ohne en."),
          ty("___ Nochevieja brindamos con cava.", "An Silvester stoßen wir mit Cava an.", ["en"], "Feste mit en, Datum mit el."),
          od("Am sechsten Januar packen die Kinder die Geschenke aus.", "El seis de enero los niños abren los regalos."),
          od("Zum Nachtisch isst man Dreikönigskuchen.", "De postre se come roscón de Reyes."),
          od("Wie feiert man bei euch Weihnachten?", "¿Cómo se celebra la Navidad en vuestra casa?"),
      ])


def main():
    out = Path(__file__).resolve().parent.parent / "data" / "grammar.json"
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from excel_exercises import add_from_excel
    add_from_excel(T)
    n = 0
    import hashlib
    for t in T:
        for it in t["items"]:
            key = json.dumps([it.get("q"), it.get("de"), it.get("ans"), it.get("opts", [None])[0]], ensure_ascii=False)
            it["id"] = t["id"] + "-" + hashlib.sha1(key.encode()).hexdigest()[:8]
            n += 1
    out.write_text(json.dumps({"topics": T}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(T)} Themen, {n} Übungen")


if __name__ == "__main__":
    main()
