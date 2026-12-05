# Contributing to Git, Docker & Kubernetes: Zero to Hero

Thank you for helping. Every fix makes the course easier for the next beginner.

## The quickest ways to help
- ⭐ **Star the repository** so more learners can find it.
- 🐞 **Report a lab that did not work for you.** [Open an issue](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/issues/new/choose) and say which lab and step, what you ran, what you saw, and your setup (Docker Desktop, kind, minikube or Killercoda, and your OS). Output that differs from the lab is worth reporting too.
- ✏️ **Fix a typo or an unclear sentence.** Small pull requests are very welcome.

## Adding or changing a lab or scenario
Every lab follows the same shape: 🎯 what you'll learn → 🧠 the concept in 60 seconds → 🧪 hands-on steps with expected output → 🏭 what changes in production → 🏆 a challenge → ✅ checkpoint quiz → 🔥 related scenarios → 🧹 cleanup. Please keep to it.

- Write for a complete beginner. Explain the *why* before the command, and show the expected output.
- Hide answers in `<details><summary>…</summary>` blocks, with a blank line after `</summary>`.
- Use the Showdown app (`apps/`) instead of introducing a new app, unless the lab needs one.
- Keep everything runnable on a laptop: Docker Desktop, kind or minikube, with no cloud account.

## Check your change before you open a pull request
```bash
python3 scripts/link-check.py                 # every link still works
./tests/labs/validate-labs.sh                 # Kubernetes lab manifests (needs a throwaway kind cluster)
./tests/scenarios/k8s.sh                      # break-and-fix scenarios (needs a throwaway kind cluster)
./cicd-observability/scripts/selftest.sh      # CI/CD track
./cloud-native-ops/scripts/selftest.sh        # cloud-native ops track
pip install mkdocs-material && python3 scripts/site/build.py serve   # preview the website at http://127.0.0.1:8000
```
Run the ones that cover the part you changed.

## Code of conduct
Be kind, patient and welcoming: many people here are taking their first steps in tech. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License
By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).
