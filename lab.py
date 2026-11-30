import argparse
import sys
from ollama import generate

def main():
    parser = argparse.ArgumentParser(description="Genera text amb Ollama.")
    parser.add_argument("prompt", type=str, nargs="?", default=None, help="El prompt a utilitzar.")
    parser.add_argument("--vegades", type=int, default=5, 
help="Nombre de vegades a generar text.")
    parser.add_argument("--temperature", type=float, 
default=1.0, help="Temperatura de la generació.")
    parser.add_argument("--seed", type=int, default=None,
help="Sembra per la generació.")
    parser.add_argument("--top_k", type=int, default=None,
help="Top K per la generació.")
    parser.add_argument("--top_p", type=float, default=None,
help="Top P per la generació.")
    parser.add_argument("--num_predict", type=int, default=None,
help="Nombre de prediccions.")
    parser.add_argument("--fitxer", type=str, default=None,
help="Fitxer per llegir el prompt.")
    parser.add_argument("--num_ctx", type=int, default=None,
help="Nombre de context.")
    parser.add_argument("--model", type=str, default="gemma3:4b",
help="Model a utilitzar.")

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()

    print(f"Prompt: {args.prompt}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")
    if args.seed is not None:
        print(f"seed: {args.seed}")
    if args.top_k is not None:
        print(f"top_k: {args.top_k}")
    if args.top_p is not None:
        print(f"top_p: {args.top_p}")
    if args.num_predict is not None:
        print(f"num_predict: {args.num_predict}")
    if args.num_ctx is not None:
        print(f"num_ctx: {args.num_ctx}")
    print(f"model: {args.model}")

    if args.fitxer is not None:
        try:
            with open(args.fitxer, "r", encoding="utf-8") as f:
                prompt = f.read()
        except Exception as e:
            print(f"Error al llegir el fitxer {args.fitxer}: {e}")
            sys.exit(1)
        if prompt is None:
            parser.print_help()
            sys.exit(0)
        
        if args.prompt is None:
            args.prompt = prompt
    elif args.prompt is None:
        parser.print_help()
        sys.exit(0)

    for i in range(args.vegades):
        r = generate(model=args.model, prompt=args.prompt, 
options={"temperature": args.temperature, "seed": args.seed, "top_k": args.top_k, "top_p": args.top_p, "num_predict": args.num_predict, 
"num_ctx": args.num_ctx})
        print(f"{i+1}. {r['response'].strip()}")
        if 'eval_count' in r:
            print(f"   Tokens generats: {r['eval_count']}")
        if 'prompt_eval_count' in r:
            print(f"   Tokens del prompt: {r.get('prompt_eval_count', 0)}")
        if 'eval_duration' in r:
            tps = r['eval_count'] / r['eval_duration'] * 1e9
            print(f"   Tokens per segon: {tps:.2f}")

if __name__ == "__main__":
    main()