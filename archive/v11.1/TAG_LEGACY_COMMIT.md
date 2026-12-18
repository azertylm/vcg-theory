# Tag `v11.1-legacy`

Dernier commit historique V11.1 (avant l'ajout de `notes_vcg.zip` et la refonte v40.2) :

```
3b32c61f46ab81e2f855a6e0ca26cc04b910be42
```

Le tag n'a pas pu être poussé sur GitHub depuis l'environnement de travail (erreur 403 du proxy, et création via l'API GitHub refusée par le mode auto). Pour le créer :

```bash
git tag v11.1-legacy 3b32c61f46ab81e2f855a6e0ca26cc04b910be42
git push origin v11.1-legacy
```

ou : `gh release create v11.1-legacy --target 3b32c61f46ab81e2f855a6e0ca26cc04b910be42 --title "v11.1-legacy (archive historique)" --notes "État historique figé avant refonte v40.2"`
