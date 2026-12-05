import gemma.gemma as gemma
import ideas
import gemma.log as log


def main() -> int:
    gemma.run()
    output : str = gemma.check_moderation(input("Gemma prompt: "))
    log.log(output, "log", "txt")
    return 0


if __name__ == "__main__":
    main()