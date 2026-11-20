from question import Question
q1=Question(1,1,"t'as de la fievre??",1,True)
print(q1)
print(q1.verifier_reponses("oui"))
print(q1.verifier_reponses("non"))
print(q1.verifier_reponses(None))
