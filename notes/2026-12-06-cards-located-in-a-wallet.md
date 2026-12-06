# Cards Located in a Wallet

*Elepod persona ontology — concept summary, 2026-12-06*

## The question

The example records where a physical thing is kept in two places. Graph 22 (the Things pod) puts Alice's cards in her wallet, and graph 115 (the Marriage License pod) puts the certified copy of her marriage license in her vault, in her attic, in her home. The second uses BFO's `located in` (`BFO_0000171`), on the grounds that a paper kept in a vault is not part of the vault. The first used `continuant part of` (`BFO_0000176`), which that same reasoning rules out: a card kept in a wallet is not part of the wallet either. One relation should say where a thing is kept, whatever the thing and whatever the place.

## What was decided

- **A card in a wallet is `located in` the wallet.** BFO's `located in` holds between two independent continuants when the first is inside the second. `continuant part of` is for a thing that makes up another, as a street is part of an address. A card can be taken out of the wallet without the wallet losing anything of itself.
- **`p:hasPhysicalCard` is unchanged.** It still records that a person possesses a card, wherever the card is, and `located in` still records separately which wallet it is currently in. The two facts are independent and complementary, as before.
- **A card's location need not be a wallet.** `located in` is the general relation, so a card kept in a drawer or a vault can say so the same way a paper original does. The shape now requires only that a card is located in at most one place, named by IRI.
- **A wallet still holds only cards.** Whatever declares itself `located in` a `p:Wallet` must be a `p:PhysicalCard`, as before.

## Changes

| File | Change |
|---|---|
| `example/pod-spaces/Alice Walker (default)/Things/Things.databook.md` | Graph 22: `:Alice_DriversLicense_Card`, `:Alice_PaymentCard`, `:Alice_HealthInsuranceCard` and `:Alice_SSNCard` are `located in` `:Alice_Wallet`; the Overview says so and why |
| `persona.ttl` (4.29.0 → 4.30.0) | `p:usesCCOProperty` lists `located in` in place of `continuant part of`; `p:hasPhysicalCard`'s comment points to `located in` |
| `shacl/persona-shacl.ttl` (shapes 4.23.0 → 4.24.0) | `:WalletShape` follows the inverse of `located in`; `:PhysicalCardShape`'s location property is `located in`, at most one IRI, with no requirement that it be a `p:Wallet` |
| `README.md` | Possession-Related Classes and Properties, and the `p:Wallet`/`p:PhysicalCard` shape summaries. The `p:PhysicalCard` summary no longer mentions an image scan, which the shape has not checked since `p:hasImageScan` was removed |
| `example.md` | The graph 22 Turtle excerpt |
| `notes/2026-12-05-credentials-carriers-and-authority.md` | A card in a wallet and a paper in a vault are both `located in` |
| `example/graphs/images/graph-22.*` | Redrawn |

## The example

```turtle
:Alice_DriversLicense_Card rdf:type persona:PhysicalDriversLicense ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Wallet .   # located in

:Alice_PaymentCard rdf:type persona:PhysicalPaymentCard ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Wallet .   # located in

:Alice_HealthInsuranceCard rdf:type persona:PhysicalHealthInsuranceCard ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Wallet .   # located in

:Alice_SSNCard rdf:type persona:PhysicalSocialSecurityCard ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Wallet .   # located in
```

The driver's license card is the same individual graph 79 records as a carrier of Alice's license: graph 22 says where the card is, graph 79 what it carries. All four of her cards are in the wallet.

## Open points

- **`images/persona-ontology/persona-card.png` is out of date.** The hand-drawn README diagram still labels the card-to-wallet edge "continuant part of", and still shows `p:hasImageScan`. It has no source in the repo, so it has to be redrawn by hand.
