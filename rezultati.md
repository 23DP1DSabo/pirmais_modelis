# Kas ir šie dati un no kurienes tie nāk?

Tie ir dati par vara ieguvi no raktuvēm dažādās valstīs un gados, kas tiek mērīts tonnās. Tie lejupielādēti no "Our World in Data" lapas par metāliem un minerāliem.
Our World in Data pats datus pats nevāc, bet gan apkopo no ASV Ģeoloģijas dienesta (USGS) un Britu Ģeoloģijas dienesta (BGS) statistikām. USGS dati ir publiski pieejami, bet BGS dati gan pieder Dabas vides pētniecības padomei (NERC).

Katrā rindā ir četras kolonnas: valsts nosaukums (Entity), valsts kods (Code), gads (Year) un saražotā vara apjoms (Copper production).

# Kas ar datiem bija nepareizi un ko es ar tiem izdarīju?

No 3228 rindām tīrīšanas skripts 01_tirisana.py izmeta 322 rindas, un failā tirs.csv palika 2906 rindas. Izmestajās rindas tika atrastas šādas kļūdas:
1. 17 rindas, kurām gads nebija lasāms kā skaitlis. Tas bija dažkārt ierakstīts kā datums ("1987-01-01"), saisināts ("'74"), vai vispār nebija norādīts.
2. 169 rindas, kur nebija nolasāms ražošanas apjoms. Tur bija, savukārt, tāds teksts kā "unknown", "-", "..", tukšas šūnas vai skaitļi ar atstarpi ("11 500").
3. 14 rindas ar gadu, kas ir pārāk novecojuši vai vienkārši neiespējami. Piemēram: 0, 1850, 2086, 2092 un 2099.
4. 31 rinda ar negatīvu ražošanas apjomu kā -20612 tonnas. Valsts nevar saražot mazāk vara nekā nekas.
5. 60 duplikāti, kas kropļotu precizitāti.
6. 31 rinda, kur vienai valstij vienā gadā bija divas dažādas vērtības. Tādos gadījumos es atstāju tikai pirmo, kas tika norādīta sarakstā.
Rindas neņemot ārā arī izlaboju valstu nosaukumus un saīsinājuma kodus. Noņēmu liekas atstarpes un standartizēju burtu lielumu, lai "  Albania ", "ZIMBABWE" un "argentina" būtu vienādā formātā, bet kodus "tur" un "mmr" kapitalizēju (padarīju par "TUR" un "MMR").
Modeli trenējot vēlāk vēl izmetu 107 kopsummas rindas no sadaļas "World", jo tās nebūtu objektīvi ņemt kopā ar pārējo valstu datiem, tā kā vesela pasaule būtu skaitīta kā viena valsts radot stipri novirzot modeļa precizitāti.

# Ko modelis prognozē un cik labi?
Modelis min, vai valsts nākamgad saražos vairāk vara nekā šogad (jā - 1, nē - 0). Tas paredz apmēram 59.3% gadījumus pareizi, bet bāzes līnija arī ir 50.9%, tātad starpība ir tikai 8.4%.
Modelis ir lēmumu koks ar max_depth=3. Tas skatās trīs kolonnas: gadu, šī gada apjomu un izmaiņu kopš iepriekšējā gada. Pēc rindu apvienošanas ar iepriekšējo un nākamo gadu palika 2563 rindas. No tām 80% tika izmantotas trenēšanai, bet 20% testēšanai.
Bāzes līnija ir vienība, ko iegūtu, ja modelis vienmēr minētu biežāko atbildi, kas šajā gadījumā ir "vara ražošana/ieguve pieaugs". Testēšanā 261 no 513 rindām bija pieaugums, kas atbilst 50,9%.
Starpība ir vērā ņemama, bet tā ir ne ļoti praktiska un būtiska. Ar 513 testa rindām kļūdas robeža ir ap 2%, tāpēc 8.4% nav kļūda, bet tomēr modeļa precizitāte ir zem 60%, kas ir apmēram uz 10% labāk par uzmestu monētu. Tas nozīmē, ka modelis prot atrast noteiktu likumsakarību/trendu, bet neprot pareizi prognozēt ražošanu. Kaut gan, ņemot vērā limitētu datu apjomu un to ka modelim nav pieejami nekādi ārējie, politiskie vai ekonomiskie faktori, šis rezultāts varētu pat būt labākais ko ir iespējams sasniegt šādos apstākļos.

# Kuras divas kolonnas izrādījās vissvarīgākās?
Svarīgākās ir šī gada apjoms (Copper production) un izmaiņa kopš iepriekšējā gada (Change since last year).
Izmaiņas svarīgums ir loģisks, jo tā ir likumsakarība no kuras atkarīgā nākotnes prognoze. Modelis to izmanto tā: ja ražošana pieauga, tas min, ka tā augs arī nākamgad. Ja tā nedaudz kritās vai nemainījās, tas min, ka neaugs. Ja tā kritās strauji (vairāk nekā par 15 950 tonnām), tas min strauju pieaugumu. Acīmredzot, vēsturiski metālu ieguvē tas ir gaidāms varbūt, jo pēc negadījumiem, streikiem vai citiem, darbu stādinošiem notikumiem, raktuvēs darbs bieži atjaunojas un strauji pieaug.
Gada vara ražošanas/ieguves apjoms arī ir loģisks. Valsts lielums pats par sevi nenosaka, vai tā nākamgad ražos vairāk, bet gan lielāko daļu svarīguma dod viena izvēle: ja apjoms pārsniedz 5,39 miljonus tonnu, koks min "nepieaugs".
Tādus apjomus sasniedz gandrīz tikai Čīle un kļūdainas rindas, piemēram, Peru 2006. gadā. Čīle ir lielais ražotājs, kuras ražošana jau ilgi neaug. Tāpēc koks apjomu izmanto, lai atpazītu vienu konkrētu valsti un tās datu kļūdas, nevis likumsakarību. Pārējie divi apjoma sadalījumi prognozi nemaina, jo abos zaros koks min to pašu atbildi.

# Viena konkrēta rinda kur modelis kļūdās.
Rinda: Peru, PER, 2006, 1 048 472 000 tonnas. Modelis prognozēja "nepieaugs", bet 2007. gadā ražošana pieauga līdz 1 190 274 000.
Šī rinda ir testēta, un modelis tajā bija pilnīgi pārliecināts: pieauguma varbūtība bija 0%. Izmaiņa ir ap 1,047 miljardiem tonnu, un tā rēķināta pret 2004. gadu (1 035 574 tonnas).
Uzskatu, ka iemesls ir datu kļūda. 2006. un 2007. gada vērtības ir 1000 reižu par lielu, iespējams, kilogramos vai citā mērvienībā, nevis tonnās. Tāpēc rinda nonāca koka zarā "apjoms virs 5,39 miljoniem tonnu", kur koks vienmēr min "nepieaugs", jo to zaru veido Čīles gadi.
Pieaugums pats par sevi bija īsts: Peru ražošana no 2006. līdz 2007. gadam patiesi pieauga pat par 14%. Modelis kļūdās nevis tāpēc, ka situācija bija neparasta, bet tāpēc, ka tīrīšana nepamanija nepareizas mērvienības.

# Ko ar šo modeli NEDRĪKST darīt?
Ar šo modeli, es stipri neieteiktu pieņemt ieguldīšanas, nospēlēšanas vai tirdzniecības lēmumus, piemēram, pirkt vai pārdot nākotnes vara ieguves līgumus, balstoties uz prognozi par kādas valsts ražošanu.
Saprotami, jo modelis kļūdās ap 4 gadījumos no 10 un ir tikai par 8.4% labāks par vienkāršu minēšanu "vienmēr pieaugs". Tas pasaka tikai konkrētu "jā" vai "nē", nevis daudzumu par cik ražošana mainīsies, tāpēc tam arī pieaugums par 1 tonnu un par 500 000 tonnām ir viens un tas pats.
Tāpat, kā jau minēts iepriekš, modelis nezina neko par citiem būtiskiem faktoriem, kas ietekmē vara ražošanu. Vara cena, jaunu raktuvju atvēršana, darbinieku vai kompāniju streiki, valsts politika, vara pieprasījums, utt. 

# Pašvērtējums
Manuprāt, pietiekami labi izdevās modelis ar 59,3% precizitāti tas pārspēja 50.9% bāzes līniju, kas tādā mērogā jau ir teicami. Tīrīšana neizdevās, jo izmeta vismaz 42 rindas, kuras varēja salabot ar formatēšanu ("1987-01-01", "'74", "11 500"), bet atstāja kļūdas, piemēram, 1000 reižu par lielus apjomus un nosaukumus kā "Wrold" un "Peu". Nākamreiz varētu mēģināt attīstīt datu tīrīšanu, jo tad es ticu arī modelis kļūtu kaut nedaudz precīzāks.