# Spēles plāns: Skaitļu duelītis
## Ievade
1. Programma pasveicina spēlētāju un prasa ievadīt viņa vārdu (`speletaja_vards`).
2. Programma prasa ievadīt varoņa bāzes spēku (`bazes_speks` kā veselu skaitli).
3. Programma prasa ievadīt veiksmes koeficientu (`veiksmes_koeficients` kā daļskaitli).
## Apstrāde
4. Programma aprēķina kopējo spēku, izmantojot formulu: bāzes spēku reizinot ar veiksmes koeficientu un pieskaitot 10.
## Izvade
5. Programma parāda formatētu teikumu ar spēlētāja vārdu un aprēķināto gala spēku.
## Mainīgie un datu tipi
| Mainīgais | Tips | Ko glabā |
|---|---|---|
| speletaja_vards | str | Varoņa vārds no input() |
| bazes_speks | int | Varoņa pamata spēks |
| veiksmes_koeficients | float | Veiksmes koeficients (daļskaitlis) |
## Formula
gala_rezultats = (bazes_speks * veiksmes_koeficients) + 10
- `speletaja_vards`, `bazes_speks` un `veiksmes_koeficients` nāk no lietotāja ievades (`input()`).
- `gala_rezultats` tiek aprēķināts programmā.
## Testēšana un secinājumi
- **Tests 1 (mazs):** bazes_speks = 10, veiksmes_koeficients = 1.2 -> Rezultāts: (10 * 1.2) + 10 = 22.0
- **Tests 2 (vidējs):** bazes_speks = 50, veiksmes_koeficients = 1.5 -> Rezultāts: (50 * 1.5) + 10 = 85.0
- **Tests 3 (liels):** bazes_speks = 100, veiksmes_koeficients = 2.0 -> Rezultāts: (100 * 2.0) + 10 = 210.0
**Secinājums:** Formulu ir vērts pārbaudīt pirms programmas rakstīšanas, lai pārliecinātos, ka matemātiskā loģika strādā pareizi un nerodas negaidīti kļūdaini vai nesaprotami rezultāti.