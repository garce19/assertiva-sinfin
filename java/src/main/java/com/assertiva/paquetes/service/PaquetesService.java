package com.assertiva.paquetes.service;

import com.assertiva.paquetes.model.PaquetesResponse;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class PaquetesService {

    /**
     * Procesa la secuencia del escáner y devuelve la codificación RLE
     * más el resumen de frecuencias totales ordenado alfabéticamente.
     *
     * Ejemplo: "aaacyyyyyyyybbuccaayy"
     *   -> sinFinCodificacion: "a3c1y8b2u1c2a2y2"
     *   -> sinFinResumen:      [[a,5],[b,2],[c,3],[u,1],[y,10]]
     */
    public PaquetesResponse procesamientoPaquetes(String sinFinPaquetes) {
        String codificacion = generarCodificacion(sinFinPaquetes);
        List<List<Object>> resumen = generarResumen(sinFinPaquetes);
        return new PaquetesResponse(codificacion, resumen);
    }

    // --- Paso 1: Run-Length Encoding (RLE) ---
    private String generarCodificacion(String secuencia) {
        StringBuilder sb = new StringBuilder();
        int i = 0;

        while (i < secuencia.length()) {
            char actual = secuencia.charAt(i);
            int contador = 1;

            while (i + contador < secuencia.length()
                    && secuencia.charAt(i + contador) == actual) {
                contador++;
            }

            sb.append(actual).append(contador);
            i += contador;
        }

        return sb.toString();
    }

    // --- Paso 2: Frecuencias totales ordenadas alfabéticamente ---
    private List<List<Object>> generarResumen(String secuencia) {
        // TreeMap ordena las claves alfabéticamente de forma automática
        Map<Character, Integer> frecuencias = new TreeMap<>();

        for (char c : secuencia.toCharArray()) {
            frecuencias.merge(c, 1, Integer::sum);
        }

        List<List<Object>> resumen = new ArrayList<>();
        for (Map.Entry<Character, Integer> entrada : frecuencias.entrySet()) {
            resumen.add(Arrays.asList(
                    String.valueOf(entrada.getKey()),
                    entrada.getValue()
            ));
        }

        return resumen;
    }
}
