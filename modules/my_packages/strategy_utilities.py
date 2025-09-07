import pandas as pd
import numpy as np
from typing import Union


class MomentumStrategyUtilities:
    
    @staticmethod
    def compute_momentum(df: pd.DataFrame, nb_period: int, nb_period_to_exclude: Union[None, int]=None,
                                exclude_last_period: bool = False):
        """
        Computes the (m-1)-month momentum.

        This function calculates the performance between `t-m` months and `t-1` months.
        For example, `compute_momentum(df, 'm', 6)` computes the momentum over the past 5 months
        (from `t-6` to `t-1`).
        """

        # Check inputs
        if not isinstance(df, pd.DataFrame):
            raise TypeError("The `df` parameter must be a pandas DataFrame.")
        if not isinstance(nb_period, int):
            raise TypeError("The `nb_period` parameter must be an integer.")
        if nb_period_to_exclude is not None:
            if nb_period_to_exclude >= nb_period:
                raise ValueError("nb_period_to_exclude must be strictly less than the nb_period")
        if nb_period > df.shape[0]:
            raise ValueError("The `nb_period` parameter must be less than the number of rows in `df`.")

        # idx_start = (df.shape[0] - 1) - nb_period
        idx_start = df.shape[0] - nb_period

        if exclude_last_period:
            idx_end = (df.shape[0]) - nb_period_to_exclude - 1
        else:
            idx_end = df.shape[0] - 1

        # Ensure the indices are within bounds
        if idx_start < 0 or idx_end <= 0:
            raise ValueError("The `m` parameter leads to out-of-bounds indices.")

        print(idx_start)
        print(idx_end)
        mom = df.iloc[idx_end,:] / df.iloc[idx_start,:] - 1
        return np.array(mom)

    @staticmethod
    def rolling_momentum(df: pd.DataFrame, nb_period: int, nb_period_to_exclude: Union[None, int] = None,
                         exclude_last_period: bool = False) -> pd.DataFrame:
        """
        Computes rolling momentum across multiple assets.
        """
        
        rolling_mom = pd.DataFrame(data=np.nan, index=df.index, columns=df.columns)
        for i_end in range(nb_period, df.shape[0]):
            print(i_end)
            df_local = df.iloc[i_end - nb_period:i_end,:]
            mom = MomentumStrategyUtilities.compute_momentum(df_local, nb_period, nb_period_to_exclude, exclude_last_period)
            rolling_mom.iloc[i_end,:] = mom

        return rolling_mom

