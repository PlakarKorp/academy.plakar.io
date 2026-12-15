---
aliases: ["/courses/protect-data-with-plakar/v1/06-names-and-secrets/"]
source_hash: "3a4e04702fe74f84a806cd5e2eb5729b4041ed1ef6e6eeff11151d54164ca6fc"
title: "Dépôts, sources et phrases secrètes nommés"
layout: "lesson"
weight: 6
summary: "Remplacez les chemins et une phrase secrète exportée par de courts noms `@names`, et sortez la phrase secrète de l'environnement de votre shell."
duration_minutes: 40
lab: "container"
concepts: ["secrets-management", "configuration"]
objectives: ["Nommer les dépôts, les sources et les destinations", "Fournir la phrase secrète sans l'exposer", "Partager la configuration sans partager les secrets"]
why: "Un dépôt chiffré déplace le problème vers la clé. Une phrase secrète placée dans une variable d'environnement finit dans l'historique du shell et dans les processus enfants ; une phrase secrète perdue pour toujours emporte les données avec elle. Les installations réelles récupèrent la clé dans un gestionnaire de secrets au moment de l'exécution, et ce gestionnaire de secrets a sa propre sauvegarde."
expected_outcome: "`plakar at @lab ls` s'exécute avec `PLAKAR_PASSPHRASE` non défini et sans demander de phrase secrète."
check: [{"q": "Quelle source de phrase secrète l'emporte lorsque plusieurs sont définies ?", "options": ["`PLAKAR_PASSPHRASE`", "L'option `-keyfile`", "La saisie interactive", "`passphrase_cmd`"], "answer": 1, "explain": "Un fichier de clé passé en ligne de commande passe en premier, puis la configuration du dépôt, puis l'environnement."}, {"q": "Où les dépôts nommés sont-ils enregistrés ?", "options": ["Dans le dépôt lui-même", "`~/.config/plakar/stores.yml`", "`/etc/plakar.conf`", "Dans l'historique du shell"], "answer": 1, "explain": "Les dépôts, les sources et les destinations ont chacun leur propre fichier YAML sous `~/.config/plakar/`."}, {"q": "Qu'apporte `passphrase_cmd` par rapport à `passphrase=` ?", "options": ["Rien", "Le secret est récupéré au moment de l'exécution et n'est jamais écrit dans la configuration", "Un chiffrement plus fort", "Cela fonctionne sans phrase secrète"], "answer": 1, "explain": "La configuration contient une commande, pas le secret : elle peut donc être partagée et versionnée."}]
troubleshoot: ["`could not resolve repository: @lab` : le dépôt n'est pas défini. Vérifiez avec `plakar store show`.", "La phrase secrète est toujours demandée : exécutez seule la commande de `passphrase_cmd` et vérifiez qu'elle n'affiche que la phrase secrète."]
---

Trois commandes gèrent les configurations nommées, enregistrées sous `~/.config/plakar/` :

| Commande | Nomme un… | Utilisé ainsi | Fichier |
| --- | --- | --- | --- |
| `plakar store` | dépôt Kloset | `plakar at @name …` | `stores.yml` |
| `plakar source` | emplacement à sauvegarder | `backup @name` | `sources.yml` |
| `plakar destination` | emplacement où restaurer | `restore -to @name …` | `destinations.yml` |

Toutes trois partagent les mêmes sous-commandes : `add`, `set`, `unset`, `show [-secrets]`, `check`, `ping`, `rm`, `import`.

## Nommer le dépôt du TP

```sh
$ plakar store add lab fs://$S
$ plakar store show
$ plakar at @lab ls
```

## Phrases secrètes, par ordre de priorité

| Méthode | Comment | Compromis |
| --- | --- | --- |
| Fichier de clé | `plakar -keyfile ~/.config/plakar/lab.key at @lab …` | Explicite à chaque commande |
| Dans la configuration du dépôt | `plakar store set lab passphrase=…` | En clair dans `stores.yml` |
| Depuis une commande | `plakar store set lab passphrase_cmd='pass show plakar/lab'` | Récupérée dans un gestionnaire de secrets au moment de l'exécution ; recommandé |
| Environnement | `PLAKAR_PASSPHRASE` | Fuit dans l'historique du shell et les processus enfants |
| Saisie interactive | aucune des méthodes ci-dessus | Interactif uniquement |

`passphrase_cmd` exécute n'importe quelle commande et lit la phrase secrète sur sa sortie : `pass`, `security find-generic-password -w` sous macOS, `op read` pour 1Password, ou `cat` d'un fichier en mode 600.

## Sources et destinations

```sh
$ plakar source add labdata fs://$HOME/plakar-lab/data
$ plakar at @lab backup @labdata                 # toute la source
$ plakar at @lab backup @labdata:docs            # relatif : ajouté au chemin de la source
$ plakar destination add drill fs:///tmp/drill
$ plakar at @lab restore -to @drill <id>
```

Pour les connecteurs distants, les options se placent dans la configuration sous la forme `option=value` et peuvent être remplacées pour une exécution avec `-o option=value`. `show` masque les secrets sauf si vous passez `-secrets`.
