package com.assertiva.paquetes.model;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

public class PaquetesRequest {

    @NotBlank(message = "La secuencia no puede estar vacía")
    @Pattern(regexp = "^[a-z]+$", message = "Solo se permiten letras minúsculas (a-z), sin ñ ni acentos")
    @Size(max = 45, message = "La secuencia no puede superar las 45 letras")
    private String sinFinPaquetes;

    public String getSinFinPaquetes() {
        return sinFinPaquetes;
    }

    public void setSinFinPaquetes(String sinFinPaquetes) {
        this.sinFinPaquetes = sinFinPaquetes;
    }
}
