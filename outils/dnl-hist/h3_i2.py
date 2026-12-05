"""Schéma idée / exemple : H3, partie I.2 « The British resistance supported by the US » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Against Britain, the German command hesitated between a direct attack and a war on the periphery, and began with the air",
        "example": "Jodl's memorandum, June 1940: either “a direct attack on the English motherland”, or “an extension of the war to peripheral areas”. This shows Germany unsure how to finish off its last enemy in the west.",
        "fr_title": "Contre le Royaume-Uni, le commandement allemand hésite entre une attaque directe et une guerre périphérique, et commence par les airs",
        "fr_ex": "Le mémorandum de Jodl, juin 1940 : soit « une attaque directe contre la métropole anglaise », soit « une extension de la guerre aux zones périphériques ». Cela montre une Allemagne qui ne sait comment abattre son dernier ennemi à l'ouest.",
    },
    {
        "title": "Bombing the cities aimed to break both industry and morale, and put civilians in the front line",
        "example": "The Blitz, 1940–41: about 43,000 civilians were killed across the United Kingdom, about half of them in London. This shows civilians made a target of war.",
        "fr_title": "Bombarder les villes vise à briser à la fois l'industrie et le moral, et place les civils en première ligne",
        "fr_ex": "Le Blitz, 1940-1941 : environ 43 000 civils sont tués dans tout le Royaume-Uni, dont environ la moitié à Londres. Cela montre des civils devenus une cible de guerre.",
        "text_sub": [("in order to break both British industry and the will of the population.", "in order to break both British industry and the will of the population; the evening raids on London's East End began on 7 September 1940.")],
        "fr_text_sub": [("pour briser à la fois l'industrie britannique et la volonté de la population.", "pour briser à la fois l'industrie britannique et la volonté de la population ; les raids du soir sur l'East End de Londres commencent le 7 septembre 1940.")],
    },
    {
        "title": "Britain held because Germany never won control of the air, and it stopped the Nazi war machine simply by holding out",
        "example": "The Battle of Britain, summer 1940: the Luftwaffe failed to win the skies over south-eastern England, and the invasion, Operation Sea Lion, was postponed indefinitely. This shows a victory won by resisting, not by defeating.",
        "fr_title": "Le Royaume-Uni tient parce que l'Allemagne n'obtient jamais la maîtrise du ciel, et il arrête la machine de guerre nazie simplement en tenant bon",
        "fr_ex": "La bataille d'Angleterre, été 1940 : la Luftwaffe ne parvient pas à dominer le ciel du sud-est de l'Angleterre, et l'invasion, l'opération Seelöwe, est reportée sans date. Cela montre une victoire obtenue en résistant, non en battant l'ennemi.",
        "text_sub": [("because Germany turned its forces against the Soviet Union.", "because Germany turned its forces against the Soviet Union: in December 1940 the first operational order for the invasion of the USSR was issued.")],
        "fr_text_sub": [("parce que l'Allemagne retourne ses forces contre l'Union soviétique.", "parce que l'Allemagne retourne ses forces contre l'Union soviétique : en décembre 1940, le premier ordre opérationnel d'invasion de l'URSS est donné.")],
    },
    {
        "title": "Two men refused defeat and the armistice: Churchill and de Gaulle",
        "example": "De Gaulle's appeal from London, 18 June 1940: “the flame of French resistance must not and shall not die”. This shows a refusal of defeat when his own government accepted it.\nAlso: Churchill, 4 June 1940: “we shall never surrender”.",
        "fr_title": "Deux hommes refusent la défaite et l'armistice : Churchill et de Gaulle",
        "fr_ex": "L'appel de De Gaulle depuis Londres, 18 juin 1940 : « la flamme de la résistance française ne doit pas s'éteindre et ne s'éteindra pas ». Cela montre un refus de la défaite quand son propre gouvernement l'accepte.\nAussi : Churchill, 4 juin 1940 : « nous ne nous rendrons jamais ».",
    },
    {
        "title": "Both men bet on a world war, won by the empires, the command of the seas and the industry of the United States",
        "example": "De Gaulle, 18 June 1940: “This is a world war”, and France can draw “on the immense industrial resources of the United States”. This shows one lost battle placed inside a global war.",
        "fr_title": "Les deux hommes parient sur une guerre mondiale, gagnée par les empires, la maîtrise des mers et l'industrie des États-Unis",
        "fr_ex": "De Gaulle, 18 juin 1940 : « Cette guerre est une guerre mondiale », et la France peut utiliser « l'immense industrie des États-Unis ». Cela montre une bataille perdue replacée dans une guerre mondiale.",
    },
    {
        "title": "Before entering the war, the United States became Britain's supplier",
        "example": "The Lend-Lease Act, March 1941: war materials lent or leased to Britain without immediate payment. This shows American factories working for Britain long before American soldiers fought.",
        "fr_title": "Avant d'entrer en guerre, les États-Unis deviennent le fournisseur du Royaume-Uni",
        "fr_ex": "La loi prêt-bail, mars 1941 : du matériel de guerre prêté ou loué au Royaume-Uni sans paiement immédiat. Cela montre les usines américaines au travail pour le Royaume-Uni bien avant que les soldats américains ne combattent.",
        "text_sub": [("The heading of this part insists on American support. ", ""), (" (chapter 1)", "")],
        "fr_text_sub": [("Le titre de cette partie insiste sur le soutien américain. ", ""), (" (chapitre 1)", "")],
    },
    {
        "title": "In a single month the war became global, and Britain was no longer alone",
        "example": "Pearl Harbor, 7 December 1941: Japan bombed the American base; on 11 December Germany and Italy declared war on the United States. This shows the wars of Europe and Asia merging into one.",
        "fr_title": "En un seul mois la guerre devient mondiale, et le Royaume-Uni n'est plus seul",
        "fr_ex": "Pearl Harbor, 7 décembre 1941 : le Japon bombarde la base américaine ; le 11 décembre, l'Allemagne et l'Italie déclarent la guerre aux États-Unis. Cela montre les guerres d'Europe et d'Asie qui se fondent en une seule.",
        "text_sub": [(" (part II)", "")],
        "fr_text_sub": [(" (partie II)", "")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H3", "I.2", IDEES)
