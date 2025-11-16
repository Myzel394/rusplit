{
  description = "rusplit";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs?ref=nixos-unstable";
    utils.url = "github:numtide/flake-utils";
  };

  outputs = { nixpkgs, utils, ... } @ inputs: 
    utils.lib.eachDefaultSystem(system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        logo = pkgs.writeText "logo.txt" ''
 ██▀███   █    ██   ██████  ██▓███   ██▓     ██▓▄▄▄█████▓
▓██ ▒ ██▒ ██  ▓██▒▒██    ▒ ▓██░  ██▒▓██▒    ▓██▒▓  ██▒ ▓▒
▓██ ░▄█ ▒▓██  ▒██░░ ▓██▄   ▓██░ ██▓▒▒██░    ▒██▒▒ ▓██░ ▒░
▒██▀▀█▄  ▓▓█  ░██░  ▒   ██▒▒██▄█▓▒ ▒▒██░    ░██░░ ▓██▓ ░ 
░██▓ ▒██▒▒▒█████▓ ▒██████▒▒▒██▒ ░  ░░██████▒░██░  ▒██▒ ░ 
░ ▒▓ ░▒▓░░▒▓▒ ▒ ▒ ▒ ▒▓▒ ▒ ░▒▓▒░ ░  ░░ ▒░▓  ░░▓    ▒ ░░   
  ░▒ ░ ▒░░░▒░ ░ ░ ░ ░▒  ░ ░░▒ ░     ░ ░ ▒  ░ ▒ ░    ░    
  ░░   ░  ░░░ ░ ░ ░  ░  ░  ░░         ░ ░    ▒ ░  ░      
   ░        ░           ░               ░  ░ ░           
'';
      in
      {
        devShells.default = pkgs.mkShell {
          packages = with pkgs; [
            uv
            python313

            shntool
            cuetools

            just

            lolcat
          ];
          shellHook = ''
            clear
            echo " "
            echo " "
            cat ${logo} | lolcat
            echo " "
            echo " "
            echo "Welcome to the rusplit development shell!"

            export LD_LIBRARY_PATH="${pkgs.python313}/lib:$LD_LIBRARY_PATH"
            export DYLD_LIBRARY_PATH="${pkgs.python313}/lib:$DYLD_LIBRARY_PATH"
          '';
        };
      }
    );
}
