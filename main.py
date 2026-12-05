import gemma.gemma as gemma
import ideas
import log


def main() -> int:
    gemma.run()
    output : str = gemma.ask_gemma(input("Gemma prompt: "))
    log.log(output, "log", "txt")
    return 0


if __name__ == "__main__":
    main()