kleuren = {
     # Normale staten
    "staat1": "\033[1;37;40m",   # Wit (Het begin van de rwina)
    "staat2": "\033[1;31;40m",   # Rood (gevaar de lil bro"s komen)
    "staat3": "\033[1;34;40m",   # Blauw (actie a sah en een beetje sneaky)
    "staat4": "\033[1;36;40m",   # Cyan (actie met een beetje loot toch)
    "staat5": "\033[1;31;40m",   # Rood (gevaar en izjen partijtje vechten)
    "staat6": "\033[1;36;40m",   # Cyan (actie en loot soort van kristal)
    "staat7": "\033[1;34;40m",   # Blauw (speeltuin en heel erg sneaky)
    "staat8": "\033[1;32;40m",   # Groen (aliens overnemen Uno reverse)
    "staat9": "\033[1;31;40m",   # Rood (gevaar en izjen ruimteschil lasers aliens alles a sah)
    "staat10": "\033[1;36;40m",  # Cyan (actie en een partijtje knokken)
    "staat11": "\033[1;35;40m",  # Paars (mysterieuze bol?????)
    "staat12": "\033[1;32;40m",  # Groen (Eindelijk weer veiligheid terug)
    "staat13": "\033[1;31;40m",  # Rood (beslissing van de Rwina)
    # Eind staten
    "staat14": "\033[1;31;40m",  # Rood (einde Rwina)
    "staat15": "\033[1;32;40m",  # Groen (goede einde Chillings a sah)
    "staat16": "\033[1;35;40m",  # Paars (mysterieus voor de secret einde)
}
RESET = "\033[0m"

staten = {
    "staat1":  {
    "text":"""Het is laat. De lucht is kapot warm, maar de stilte voelt niet goed man.
Buurtvader loopt over het plein met zn Guccivestje, goudenSMG(P90) op de rug.
Hij hoort uit het niks RWINA. Mensen schreeuwen bij het basketbalveld.
Dan schijnen er groene lichten in de lucht. Niet goed bro""",
    "choices": {
        "Sprintje trekken.": "staat2",
        "Tranquillo kijken.": "staat3"
        
               }
    },

"staat2":  {
    "text": """Drie lil bro's gooien granaten naar elkaar.
Het is echt rwina want wat verwacht je anders als 3 little aliens granaten naar elkaar gooien. Buurtvader roept:  HEEEYY dit is mijn veld a sah! 

De aliens draaien zich om met roden ogen en scherpe klauwen ik zeg je eerlijk ze zien er lijp uit.""",
    "choices": {
        "SMG pakken.": "staat4",
        "Knuppel pakken.": "staat5"
                
                
                }
    },

"staat3":  {
    "text": """De steeg zit vol met rook als een shisha lounge waar Buurtvader vaak naartoe gaat. Buurtvader ruikt izjen chemische geur.
    Uit de rook komt izjen drone met rode ogen en lasers.
    Buurtvader trekt sprintje achter en zoekt cover bij een container.""" ,
    "choices": {
        "Drone neerhalen.": "staat6",
        "Sneaken naar het park.": "staat7"
               
               
                }
    },
    
"staat4": {
    "text": """De kogels vliegen hier bro elke kant op. Twee aliens zijn geraakt door Buurtvader zijn aimbot. Hij heeft ze gepakt.
De derde rent weg (buurtvader gunde hem hij dacht als ik ze alle 3 kill is beetje hayeck) en dropt een mythic chest.
Buurtvader kijkt naar de chest hij denkt wajow gekke loot straks krijgt hij nog gouden scar.""",
    "choices": {
        "Chest openen.": "staat8",
        "Chest wegschoppen.": "staat9"
                }
    },
    
"staat5": {
    "text": """Buurtvader haalt gelijk uit hij is niet op grappen.
BAM eentje krijgt een volle knuppel op zn hoofd de tweede grijpt Buurtvader zn been en Buurtvader word tegen een paal geduwd daarna haalt ie hem gelijk uit 2 keer zelfs omdat hij zo koppig was.
Maar er komt versterking die kippetjes hebben dat weer geregeld. Zes nieuwe aliens spawnen uit een groene straal.""",
    "choices": {
        "SMG pakken no mercy.": "staat10",
        "Dekking zoeken.": "staat7"
                }
   },

"staat6": {
    "text": """Buurtvader haalt die drone neer het was zo makkelijk hij killde hem met noscope was gruwelijk.
De drone valt maar laat een blauw gekke soort van kristal vallen. 
"Buurtwacht begint parra te worden en hoort stemmen in zijn hoofd. De stemen zeg join ons of we killen je.""",
    "choices": {
        "Kristal meenemen.": "staat8",
        "Kristal kapotschieten.": "staat9"
                }
    },

"staat7": {
    "text": """De speeltuin is een gekke slagveld. Aliens hebben beef met de buurt ze proberen om de aliens tegen te houden maar ja die aliens zijn met veel a sah." 
"Buurtvader zegt: Iedereen zoek dekking Ik regel dit ff snel snel! In de schommel hangt een bol die licht geeft.""",
    "choices": {
        "De bol schieten met SMG.": "staat11",
        "De bol in ∞ stukjes slaan.": "staat12"
               }
    },

"staat8": {
    "text": """Buurtvader houdt het gekke kristal vast. Het klopt net als zijn hartslag kapot raar.
Hamid komt uit de rook met een gouden helm en een laptop. 
Deze gekke ding bestuurd die lil bro's! Roept hij.""",
    "choices": {
        "Aliens overnemen dus uno reverse.": "staat13",
        "Kapotslaan met de knuppel.": "staat12"
               }
    },
    
"staat9": {
    "text": """Hij duikt als alsof hij olympisch record heeft achter een auto.
"Een alien schiet een gekke laser de zijkant van de auto smelt.
Buurtvader was bijna klaar nu is hij echt parra op die aliens.
Buurtvader kijkt naarboven daar zweeft een schip met veel lampen en lasers.""",
    "choices": {
        "Klaar maken voor rwina.": "staat10",
        "Vluchten in snackbar misshien frietje pakken.": "staat13"
               }
    },
    
"staat10": {
    "text": """Eerst overal rook en licht.
Buurtvader pakt zijn SMG en knuppel hij vecht als Rambo hij maakt gekke combo's.
Aliens vallen neer je hoort sirenes van politie nu pas komen ze nadat Buurtvader al hun tanden eruit gehaald heeft.
Mensen gaan los ze schreeuwen wajow buurtvader is kapot gek. Buurtvader voelt zn aura.
Hamid belt Buurtvader en zegt Die bal in het park is hun kern! Vernietig het nu""",
    "choices": {
        "Voor nu en altijd slopen.": "staat12",
        "Alles in de fik steken met benzine en Cobra 6. Kamikaze actie.": "staat14"
               }
    },
    
"staat11": {
    "text": """De bol vangt alle alle kogels zonder damage lijkt het.
Dan ontploft hij maar niet met vuur maar er komt licht alsof het een openbaring is.
Buurtvader zweeft even in de lucht als Goku met ogen wit en hoort kapot veel stemmen tegelijk hij wordt parra.
De stem zegt Wie de flip ben jij?""",
    "choices": {
        "De bol antwoordt geven.": "staat16",
        "Niks zeggen en die bal vernietigen.": "staat14"
               }
    },
    
"staat12": {
    "text": """BOEM!!! De knuppel breekt de bol weer in ∞ stukjes.
De grond trilt de kracht was abnormaal a sah en het schip dat eerst ze3ma drijgend leek is nu neergestort in het park.
Aliens verdwijnen alsof hun controller disconnected is.
Buurtvader denkt eindelijk klaar met die Rwina ik moet nog morgen werken bro.""",
    "choices": {
        "De buurt eindelijk veiligstellen.": "staat15",
        "De ∞ stukjes onderzoeken.": "staat8"
               }
    },
    
"staat13": {
    "text": """Binnen in de snackbar zet Hamid zijn laptop neer.
Het scherm laat zien: Alien netwerk over nemen of niet. Buurtvader moet bepalen of ze blijven of verdwijnen.""",
    "choices": {
        "De controle overnemen.": "staat15",
        "Alles vernietigen een Rwina.": "staat14"
               }
    },
    
"staat14": {
    "text": """Buurtvader vernietigt alles en ook echt alles wat er is
Een hele zee van vuur en lasers overspoelt de wijk dit is echt een voorbeeld van Rwina. 
Het schip crasht de energie is verdwenen en alles is stil. 

Geen aliens meer Geen licht Alleen nog rook en stilte.
De stad overleeft het maar de vraag is of Hamid en Buurtvader het hebben overleefd. Bovendien voelt het leeg. Niet meer hetzelfde als vroeger
EINDE: De Prijs van Bescherming""",
    "choices": {} 
 },
    


"staat15": {
    "text": """De volgende ochtend schijnt de zon mooi weertje Hamid heeft werk afgezegd na izjen gekke avond.
De aliens zitten met mensen aan tafel thee en broodjes maar Buurtvader vertrouwt ze nog steeds niet geen alien mag in zn aura komen anders SMG of knuppel op zn hoofd.
Kinderen spelen weer op het veld. 
Hamid lacht. Je hebt ze niet verslagen, maar een goed lesje geleerd.
Buurtvader kijkt naar de lucht. Rwina of niet deze buurt blijft van ons zolang ik hier leef a sah.
EINDE: Buurtvader de Legende die Aliens heeft gegeten.""",
    "choices": {}
 },

              

        
    

    

"staat16": {
    "text": """De bol geeft antwoordt met een gekke knal. Buurtvader wordt opgezogen door de bol ineens staat buurtvader in een gekke ruimte vol oude wapens en camera's die heel de buurt laat zien.

Hamid is ook meegezogen hij zegt: Ey bro deze bol was geen wapen maar een leipe code tot jouw eigen hoofdkwartier. Buurtvader zegt: Ey Hamid deze bol heeft mij niet aangevallen hij heeft mij de gekste buurtvader van de wereld gemaakt a sah.

Buurtvader ziet een gouden kluis hij opent de kluis. Binnen ligt een exotic SMG met gouden letters
de gekste...""",
    "choices": {}
    }
}


 
    
    
        


def start():
    staat = staat1
    print (staat["text"])
    for i in staat1["choices"]:
        print (i)

    keuze = input("welke kant ga je op ").lower()
    if keuze == "links":
        print (staat3["text"])
    elif keuze == "boven":
        print (staat2["text"])
    elif keuze == "rechts":
        print (staat2["text"])
    else:
        print(staat3["text"])     
def inputcheck(keuze,keuzes,huidigestaat):
    if keuze in keuzes:
        return keuzes[keuze], True
    else:
        return huidigestaat, False

def FSM(staat):
    while True:
     
        if staat in kleuren:
            print(kleuren[staat] + staten[staat]["text"] + RESET)
        else:
            print(staten[staat]["text"])   
        if staten[staat]["choices"] == {}:
           
            print("\n\033[1;33;40m Dit was de Rwina \033[0m")
            keuze = input("\033[1;36;40m Wil je opnieuw beginnen? ja of de nee?): \033[0m").lower()
            if keuze == "ja":
                print("\033[1;34;40m Buurtvader staat klaar voor de Rwina opnieuw starten a sah\033[0m\n")
                staat = "staat1"
                continue
            else:
                print("\033[1;31;40m Bedankt voor het spelen bro! Volgende rwina zie ik jouw weer saffi.\033[0m")
                return  

        
        print("\n\033[1;93;40m Uw keuzes zijn:\033[0m")
        correctantwoord = False
        while not correctantwoord:
            for keuze in staten[staat]["choices"]:
                print("\033[1;32;40m" + keuze + "\033[0m")
            invoer = input("\033[1;37;40m Wat is uw keuze: \033[0m")
            staat, correctantwoord = inputcheck(invoer, staten[staat]["choices"], staat)





            


FSM("staat1")


    