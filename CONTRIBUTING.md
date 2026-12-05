# Contributing to Git, Docker & Kubernetes: Zero to Hero

Thank you for being here. The most useful fixes come from someone who got stuck on a step and took two minutes to say so. Every one of those makes it easier for the next beginner.

## The quickest ways to help
- **Star the repository.** It's how other learners find it.
- **Tell me when a lab didn't work for you.** [Open an issue](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/issues/new/choose) and say which lab and step, what you ran, what you saw, and your setup (Docker Desktop, kind, minikube or Killercoda, and your OS). If your output just looks different from what the lab shows, that's worth reporting too. Tools change, and I'd like to know.
- **Fix a typo or a sentence that confused you.** Small pull requests are very welcome. If it confused you, it confused others.

## Adding or changing a lab or scenario
Every lab follows the same shape: what you'll learn, the concept in about a minute, hands-on steps with expected output, what changes in production, a challenge, a checkpoint quiz, related scenarios and cleanup. Please keep to it. Learners rely on knowing where they are.

- Write for a complete beginner, the way you'd explain it to a friend sitting next to you. Give the *why* before the command, and show the output they should expect.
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
Be kind and patient. A lot of people here are taking their very first steps in tech, and I want them to feel welcome asking anything. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License
By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).
