# KSeF API — rozliczanie wpłat za kilka grup faktur

Jeden przelew obejmuje kilka identyfikatorów zbiorczych KSeF? Sprawdź proponowany podział wpłaty i saldo każdej faktury przed zaksięgowaniem.

**[Płatny dostęp w RapidAPI](https://rapidapi.com/WorksBienStudiosInc/api/match-ksef-group-payments/pricing)** · [Przykład i pytania po polsku](https://apis.worksbienstudios.com/ksef-payment-matching/pl/) · [English](README.md)

## Przykład rozliczenia

Do zapłaty są cztery faktury po 100 zł. Klient wpłacił łącznie 100 zł. Jeśli przypiszesz kolejno 10, 20, 30 i 40 zł, do zapłaty pozostanie 90, 80, 70 i 60 zł, czyli razem 300 zł. Zobacz [dane wejściowe](request.json) i [wynik](response.json).

## Integracja z systemem księgowym

1. Ustal lokalnie, które faktury obejmuje każdy identyfikator zbiorczy. Nadaj grupom i fakturom tymczasowe numery. Ta sama faktura musi mieć ten sam numer we wszystkich grupach.
2. Kwoty w złotych przelicz na grosze i przekaż jako tekst. W polu `amountMinor` kwota 100 zł ma wartość `"10000"`.
3. Wywołaj `checkGroupReceipt`. Wynik `PROPOSE` oznacza propozycję do weryfikacji. Przy `OVERLAP` sprawdź, w których grupach powtarza się faktura. API nie księguje wpłaty.

Jedno żądanie może obejmować jeden przelew, do 20 grup i 500 pozycji, łącznie do 64 KiB. Nie przesyłaj prawdziwych numerów KSeF, danych bankowych ani danych klientów.

## Pierwsze wywołanie

Po wykupieniu dostępu ustaw `RAPIDAPI_KEY` na serwerze. W katalogu repozytorium uruchom `python3 client.py --send` lub `node client.mjs --send`. Każde polecenie wysyła osobne płatne żądanie. Bez opcji `--send` zobaczysz tylko zapisany przykład.
