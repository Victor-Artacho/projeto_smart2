function gerarDadosIot(){
    return {
        avaliacao: (5 + Math.random() * 5).toFixed(2), // Gerando valor entre 5 e 10
        energia: (100 + Math.random() * 400).toFixed(2),
        ocupacao: Math.floor(Math.random() * 10)
    }
};
