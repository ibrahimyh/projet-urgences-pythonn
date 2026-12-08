from dataclasses import dataclass ,field

            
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
  
