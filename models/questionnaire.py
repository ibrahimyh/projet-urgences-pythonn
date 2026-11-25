from dataclasses import dataclass ,field
@dataclass
class Questionnaire:
    id_questionnaire: int
    description: str
    # la liste est vide par defaut
    questions: list = field(default_factory=list)

    def ajouter_question(self,question):
        self.questions.append(question)

    def supprimer_question(self,id_question):
        for q in self.questions:
            if q.id_question==id_question:
               self.questions.remove(q)
               return True
        return False 
            
@dataclass
class Reponse:
    id_reponse: int
    id_evaluation: int
    id_question: int
    libelle_reponse: int
    point: int = 0

    def modifier_reponses(self,libelle,point):
       if libelle is None or str(libelle).strip=="":
          raise ValueError("la réponse ne peut pas être vide")
       self.libelle_reponse = libelle
       self.point = point

    def consulter_question(self):
       return f"Question {self.id_question} : {self.libelle_reponse} ({self.point} pts)"
       


@dataclass
class Priorite:
    id_priorite: int #1
    niveau: str #P1
    discription: str #urgent
    couleur: str #rouge

    
       

    

# stock le resultat de questionnaire avec tous les info
@dataclass
class Evaluation:
    id_evaluation: int
    id_passage: int
    id_questionnaire: int
    id_priorite: int
    data_evaluation: str
    score: int 
    reponses: list=field(default_factory=list)

#elle permet de calculer le bn de point de chaque evaluation
    def calculer_score(self):
     self.score=sum(r.point for r in self.reponses)
     return self.score

# pour pouvoir inserer la liste des reponses dans l'evaluation
    def ajouter_reponse(self,reponse):
      self.reponses.append(reponse)

@dataclass
class Question :
  id_question:int
  id_questionnaire:int
  libelle:str
  ordre_dans_questionnaire:int
  obligatoire:bool
  choix :dict = field(default_factory = dict) #choix=> {"oui" :0,"non":10}

  def verifier_reponses(self,reponse):
    if self.obligatoire and (reponse is None or reponse.strip()==""):
      return not self.obligatoire 
    return True

   #   recuperer le point de la reponse qui es deja stocké dans le dictionnaire choix dans la class question
  def point_pour(self,reponse):
   if reponse not in self.choix:
      raise ValueError("Réponse invalide")
   return self.choix[reponse]   # choix={reponse:point} donc on recupére point
  
