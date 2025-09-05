# LES FONCTIONS : PROJET QUESTIONNAIRE
#
# Question : Quelle est la capitale de la France ?
# (a) Marseille
# (b) Nice
# (c) Paris
# (d) Nantes
#
# Votre réponse :
# Bonne réponse / Mauvaise réponse

# ...
# Question : Quelle est la capitale de l'Italie ?
# ...
#
# 4 questions

"""
class : 
    --> Questions
        données --------:
            --> titre, 
        def --------------: 
            --> Demander 
            --> Verifier  
            --> Afficher
        variables d'instances ---------:
            --> self.titre 
            --> self.[choix] 
            --> self.reponse
        variables de classe ---------:
            --> Score = 0

"""

class Question:
    def __init__(self, titre, reponses, bonnes_reponses):
        self.titre = titre
        self.reponses = reponses
        self.bonnes_reponses = bonnes_reponses
    def poser_question(self):
        # titre_question, r1, r2, r3, r4, choix_bonne_reponse
        choix = self.reponses
        bonne_reponse = self.bonnes_reponses
        print("QUESTION")
        print("  " + self.titre)
        for i in range(len(choix)):
            print("  ", i+1, "-", choix[i])
        print()
        resultat_response_correcte = False
        reponse_int = Question.demander_reponse_numerique_utlisateur(1, len(choix))
        if choix[reponse_int-1].lower() == bonne_reponse.lower():
            print("Bonne réponse")
            resultat_response_correcte = True
        else:
            print("Mauvaise réponse")
            
        print()
        return resultat_response_correcte
    def demander_reponse_numerique_utlisateur(min, max):
        reponse_str = input("Votre réponse (entre " + str(min) + " et " + str(max) + ") :")
        try:
            reponse_int = int(reponse_str)
            if min <= reponse_int <= max:
                return reponse_int
            print("ERREUR : Vous devez rentrer un nombre entre", min, "et", max)
        except:
            print("ERREUR : Veuillez rentrer uniquement des chiffres")
        return Question.demander_reponse_numerique_utlisateur(min, max)
    
class Questionnaire:
    def __init__(self, questionnaire):
        self.score = 0
        self.questionnaire = questionnaire
    def LancerQuestionnaire(self):
        for i in self.questionnaire:
            if Question(*i).poser_question():
                self.score += 1
        print()
        print("Votre score est de :", self.score, "/", len(self.questionnaire[1]))

Questionnaire(
    (
        ("Quelle est la capitale de la France ?", ("Marseille", "Nice", "Paris", "Nantes", "Lille"), "Paris"), 
        ("Quelle est la capitale de l'Italie ?", ("Rome", "Venise", "Pise", "Florence"), "Rome"),
        ("Quelle est la capitale de la Belgique ?", ("Anvers", "Bruxelles", "Bruges", "Liège"), "Bruxelles")
    )
).LancerQuestionnaire()





